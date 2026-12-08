import argparse
import sys

import requests
from dotenv import find_dotenv, load_dotenv
from openai import OpenAI

from cli_brochure_ai_generator.brochure import create_website_brochure

_MODEL = "gpt-6-luna"


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape a company website and generate a brochure with an LLM.")
    parser.add_argument("company_name", help='company name, e.g. "Toptal"')
    parser.add_argument("url", help="landing page URL, e.g. https://www.toptal.com")
    args = parser.parse_args()

    load_dotenv(find_dotenv())
    client = OpenAI()

    try:
        create_website_brochure(client, _MODEL, args.company_name, args.url)
    except requests.RequestException as error:
        sys.exit(f"Failed to fetch {args.url}: {error}")
