from collections.abc import Iterator

import gradio as chat
from dotenv import find_dotenv, load_dotenv
from gradio.components.chatbot import NormalizedMessageDict
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam


def main() -> None:
    load_dotenv(find_dotenv())

    client = OpenAI()
    system_prompt = "You are a helpful assistant that responds in markdown without code blocks"

    def to_openai_message(entry: NormalizedMessageDict) -> ChatCompletionMessageParam:
        text = "".join(part["text"] for part in entry["content"] if part["type"] == "text")
        match entry["role"]:
            case "user":
                return {"role": "user", "content": text}
            case "assistant":
                return {"role": "assistant", "content": text}
            case "system":
                return {"role": "system", "content": text}

    def message_stream(prompt: str, history: list[NormalizedMessageDict]) -> Iterator[str]:
        messages: list[ChatCompletionMessageParam] = [
            {"role": "system", "content": system_prompt},
            *(to_openai_message(entry) for entry in history),
            {"role": "user", "content": prompt},
        ]

        stream = client.chat.completions.create(
            model="gpt-6-luna", reasoning_effort="none", messages=messages, stream=True
        )

        result = ""
        for chunk in stream:
            result += chunk.choices[0].delta.content or ""
            yield result

    view = chat.ChatInterface(fn=message_stream)
    view.launch()
