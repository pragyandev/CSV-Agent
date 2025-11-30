import re
import pandas as pd
from openai import OpenAI
from pandasai import SmartDatalake
from pandasai_openai import OpenAI as pd_openai
from settings import settings


def get_openai_client():
    return OpenAI(api_key=settings.OPENAI_API_KEY, base_url=settings.OPENAI_BASE_URL)


def load_tables(table_paths: list[str]):
    openai_client = pd_openai(api_base=settings.OPENAI_BASE_URL, api_key=settings.OPENAI_API_KEY,
                              model=settings.OPENAI_MODEL_NAME)
    dfs = []
    for path in table_paths:
        dfs.append(pd.read_csv(path))  # pass path to SmartDatalake — paths accepted
    return SmartDatalake(dfs, config={"llm": openai_client, "max_retries": 5})


def response_formatter(text):
    pattern = re.compile(r"(?s)```json\s*(.*?)\s*```")
    match = pattern.search(text)
    if match:
        json_block = match.group(1)

    return json_block

