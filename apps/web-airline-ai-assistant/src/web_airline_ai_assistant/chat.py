from collections.abc import Iterator

from gradio.components.chatbot import NormalizedMessageDict
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

_SYSTEM_PROMPT = "You are a helpful assistant that responds in markdown without code blocks"


def _to_openai_message(entry: NormalizedMessageDict) -> ChatCompletionMessageParam:
    text = "".join(part["text"] for part in entry["content"] if part["type"] == "text")
    match entry["role"]:
        case "user":
            return {"role": "user", "content": text}
        case "assistant":
            return {"role": "assistant", "content": text}
        case "system":
            return {"role": "system", "content": text}


def message_stream(client: OpenAI, prompt: str, history: list[NormalizedMessageDict]) -> Iterator[str]:
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": _SYSTEM_PROMPT},
        *(_to_openai_message(entry) for entry in history),
        {"role": "user", "content": prompt},
    ]

    stream = client.chat.completions.create(model="gpt-6-luna", reasoning_effort="none", messages=messages, stream=True)

    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result
