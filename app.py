# app.py
import os
import json
from dotenv import load_dotenv
import gradio as gr

from agent import manager_decide, answer_with_data
from settings import settings

load_dotenv()


def chat_fn(user_message, chat_history):
    """
    Gradio chat function. Takes user_message (str) and chat_history (list of tuples).
    Uses your agent logic: manager_decide → maybe data query → summarization → answer.
    Returns updated chat history (list).
    """
    history = chat_history or []
    # 1. Manager selects table(s) or returns reply
    mgr_result = manager_decide(user_message)
    if mgr_result.get("type") == "reply":
        assistant_reply = mgr_result.get("reply")
    elif mgr_result.get("type") == "tables":
        tables = mgr_result.get("tables")
        # call data + summarization
        assistant_reply = answer_with_data(tables, user_message)
    else:
        assistant_reply = "Sorry, I could not interpret your request."

    # append to history
    history.append({"role": "user", "content": user_message})
    history.append({"role": "assistant", "content": assistant_reply})
    return history, history


if __name__ == "__main__":
    with gr.Blocks() as demo:
        gr.Markdown("## CSV-Q&A Agent")

        chatbot = gr.Chatbot()        # main chat window
        state = gr.State([])         # state to hold history

        user_input = gr.Textbox(
            placeholder="Ask a question about your data...",
            label="Your question"
        )
        send = gr.Button("Send")

        send.click(fn=chat_fn, inputs=[user_input, state], outputs=[chatbot, state])

    demo.launch(share=True)
