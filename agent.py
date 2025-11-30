import json
from common import get_openai_client, load_tables, response_formatter
from settings import settings, schema
from prompts import manager_system_prompt, summarization_system_prompt


openai_client = get_openai_client()


# Manager LLM decides which tables or responds directly
def manager_decide(question: str) -> dict:
    table_schema = json.dumps(schema.model_dump(), indent=2, sort_keys=True)
    prompt = manager_system_prompt.format(table_list = table_schema, user_question=question)
    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": question},
    ]
    resp = openai_client.chat.completions.create(messages=messages, model=settings.OPENAI_MODEL_NAME)
    text = response_formatter(resp.choices[0].message.content.strip())

    # Try parse JSON if tables list returned
    try:
        j = json.loads(text)
        if "tables" in j and isinstance(j["tables"], list):
            return {"type": "tables", "tables": j["tables"]}
    except json.JSONDecodeError:
        pass

    # Otherwise treat as direct reply
    return {"type": "reply", "reply": text}


def answer_with_data(tables: list[str], question: str):
    paths = []
    for t in tables:
        p = schema.tables[t].path
        if p:
            paths.append(p)
    if not paths:
        return "No valid tables found.", None

    dl = load_tables(paths)
    # Ask PandasAI on the datalake
    resp = dl.chat(question)

    print(resp)

    messages = [
        {"role": "system", "content": summarization_system_prompt},
        {"role": "user", "content": f"## User Question: {question} \n\n ## Supporting Data: {resp}"}
    ]

    summarized_answer = openai_client.chat.completions.create(messages=messages, model=settings.OPENAI_MODEL_NAME)

    final_answer = json.loads(response_formatter(summarized_answer.choices[0].message.content.strip()))["summary"]

    return final_answer


if __name__ == "__main__":
    question = ""
    print(f"User Question: {question}", end = "\n")
    tables = manager_decide(question)
    print(f"Selected Tables: {tables['tables']}", end="\n")
    final_answer = answer_with_data(tables["tables"], question)
    print(f"Final Response: {final_answer}")

