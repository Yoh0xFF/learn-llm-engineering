from dotenv import find_dotenv, load_dotenv
from openai import OpenAI

from cli_llm_brochure.brochure import create_website_brochure

load_dotenv(find_dotenv())

model = "gpt-6-luna"
client = OpenAI()


def main() -> None:
    create_website_brochure(client, model, "Toptal", "https://www.toptal.com")
