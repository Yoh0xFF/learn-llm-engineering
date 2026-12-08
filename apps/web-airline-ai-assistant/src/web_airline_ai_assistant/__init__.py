import gradio as chat
from dotenv import find_dotenv, load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam


def main() -> None:
    load_dotenv(find_dotenv())

    client = OpenAI()

    def _message(prompt: str) -> str:
        messages: list[ChatCompletionMessageParam] = [
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": prompt},
        ]

        response = client.chat.completions.create(model="gpt-6-luna", reasoning_effort="none", messages=messages)
        return response.choices[0].message.content or ""

    chat.Interface(fn=_message, inputs="textbox", outputs="textbox", flagging_mode="never").launch()
