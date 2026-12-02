from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from rich.live import Live
from rich.markdown import Markdown

from cli_llm_brochure.relevant_links import select_website_relevant_links
from cli_llm_brochure.scraper import fetch_website_content

website_brochure_system_prompt = """
You are an assistant that analyzes the contents of several relevant pages from a company website
and creates a short brochure about the company for prospective customers, investors and recruits.
Respond in markdown without code blocks.
Include details of company culture, customers and careers/jobs if you have the information."""


def _fetch_website_and_relevant_links(client: OpenAI, model: str, url: str) -> str:
    content = fetch_website_content(url)
    relevant_links = select_website_relevant_links(client, model, url)

    result = f"# Landing Page:\n\n{content}\n\n## Relevant Links:\n\n"
    for link in relevant_links:
        result += f"### Link: {link.type}\n\n"
        link_contenrt = fetch_website_content(link.url)
        result += f"{link_contenrt}\n\n"
    return result


def _build_website_brochure_user_prompt(client: OpenAI, model: str, company_name: str, url: str) -> str:
    content = _fetch_website_and_relevant_links(client, model, url)
    content = content[:5000]

    return f"""
    You are looking at a company called: {company_name}
    Here are the contents of its landing page and other relevant pages;
    use this information to build a short brochure of the company in markdown without code blocks.

    {content}
    """


def create_website_brochure(client: OpenAI, model: str, company_name: str, url: str):
    user_prompt = _build_website_brochure_user_prompt(client, model, company_name, url)
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": website_brochure_system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    stream = client.chat.completions.create(model=model, reasoning_effort="none", messages=messages, stream=True)

    print("\n\n")
    text = ""
    with Live(Markdown(""), refresh_per_second=10) as live:
        for chunk in stream:
            content = chunk.choices[0].delta.content or ""
            text += content
            live.update(Markdown(text))
    print("\n\n")
