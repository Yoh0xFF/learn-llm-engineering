from dotenv import find_dotenv, load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

_MODEL = "gpt-6-luna"


def _say_hello(client: OpenAI) -> None:
    message = "Hello, GPT! This is my first ever message to you! Hi!"
    messages: list[ChatCompletionMessageParam] = [{"role": "user", "content": message}]

    response = client.chat.completions.create(model=_MODEL, reasoning_effort="none", messages=messages)
    content = response.choices[0].message.content
    print(f"\nResponse from LLM: {content}\n")


def _do_simple_math(client: OpenAI) -> None:
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "What is 2 + 2?"},
    ]

    response = client.chat.completions.create(model=_MODEL, reasoning_effort="none", messages=messages)
    content = response.choices[0].message.content
    print(f"\nResponse from LLM: {content}\n")


def main() -> None:
    load_dotenv(find_dotenv())
    client = OpenAI()

    _say_hello(client)
    _do_simple_math(client)
