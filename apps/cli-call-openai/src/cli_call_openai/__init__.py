import os

from dotenv import find_dotenv, load_dotenv


def main() -> None:
    load_dotenv(find_dotenv())

    print(
        f"Hello from cli-call-openai! This is OpenAI key: {os.environ.get('OPENAI_API_KEY')}"
    )
