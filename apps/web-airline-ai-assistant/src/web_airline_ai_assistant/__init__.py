from functools import partial

import gradio as gr
from dotenv import find_dotenv, load_dotenv
from openai import OpenAI

from web_airline_ai_assistant.chat import message_stream


def main() -> None:
    load_dotenv(find_dotenv())

    client = OpenAI()

    view = gr.ChatInterface(fn=partial(message_stream, client))
    view.launch()
