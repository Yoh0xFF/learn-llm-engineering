from dotenv import find_dotenv, load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

load_dotenv(find_dotenv())

MODEL = "gpt-6-luna"
client = OpenAI()


def say_hello():
    message = "Hello, GPT! This is my first ever message to you! Hi!"
    messages: list[ChatCompletionMessageParam] = [{"role": "user", "content": message}]

    response = client.chat.completions.create(model=MODEL, reasoning_effort="none", messages=messages)
    content = response.choices[0].message.content
    print(f"\nResponse from LLM: ${content}\n")


def do_simple_math():
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Waht is 2 + 2?"},
    ]

    response = client.chat.completions.create(model=MODEL, reasoning_effort="none", messages=messages)
    content = response.choices[0].message.content
    print(f"\nResponse from LLM: ${content}\n")


def main() -> None:
    load_dotenv(find_dotenv())

    say_hello()
    do_simple_math()
