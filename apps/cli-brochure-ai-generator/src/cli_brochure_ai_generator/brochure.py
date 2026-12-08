import sys
from urllib.parse import urljoin

import requests
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from rich.live import Live
from rich.markdown import Markdown

from cli_brochure_ai_generator.relevant_links import select_website_relevant_links
from cli_brochure_ai_generator.scraper import extract_content, extract_links, fetch_page, fetch_website_content

# Every fetched page is sent to the model: landing page + up to this many link pages, 2,000 chars each.
_MAX_RELEVANT_LINKS = 4

_WEBSITE_BROCHURE_SYSTEM_PROMPT = """
You are an assistant that analyzes the contents of several relevant pages from a company website
and creates a short brochure about the company for prospective customers, investors and recruits.
Respond in markdown without code blocks.
Include details of company culture, customers and careers/jobs if you have the information."""


def _collect_website_content(client: OpenAI, model: str, url: str) -> str:
    landing_page = fetch_page(url)
    links = extract_links(landing_page, url)  # before extract_content, which strips tags from the page
    content = extract_content(landing_page)

    relevant_links = select_website_relevant_links(client, model, url, links)[:_MAX_RELEVANT_LINKS]

    sections = [f"# Landing Page:\n\n{content}", "## Relevant Links:"]
    for link in relevant_links:
        link_url = urljoin(url, link.url)  # in case the model returns a relative URL
        try:
            link_content = fetch_website_content(link_url)
        except requests.RequestException as error:
            print(f"Skipping {link_url}: {error}", file=sys.stderr)
            continue
        sections.append(f"### Link: {link.type}\n\n{link_content}")
    return "\n\n".join(sections)


def _build_website_brochure_user_prompt(client: OpenAI, model: str, company_name: str, url: str) -> str:
    content = _collect_website_content(client, model, url)

    return f"""
    You are looking at a company called: {company_name}
    Here are the contents of its landing page and other relevant pages;
    use this information to build a short brochure of the company in markdown without code blocks.

    {content}
    """


def create_website_brochure(client: OpenAI, model: str, company_name: str, url: str) -> str:
    """Stream the brochure to the terminal as rendered markdown and return its full text.

    Raises requests.RequestException if the landing page can't be fetched.
    """
    user_prompt = _build_website_brochure_user_prompt(client, model, company_name, url)
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": _WEBSITE_BROCHURE_SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

    stream = client.chat.completions.create(model=model, reasoning_effort="none", messages=messages, stream=True)

    print()
    text = ""
    with Live(Markdown(""), refresh_per_second=10) as live:
        for chunk in stream:
            if chunk.choices and (delta := chunk.choices[0].delta.content):
                text += delta
                live.update(Markdown(text))
    print()
    return text
