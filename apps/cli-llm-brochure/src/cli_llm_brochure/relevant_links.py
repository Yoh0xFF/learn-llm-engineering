from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from pydantic import BaseModel


class WebsiteLink(BaseModel):
    type: str
    url: str


class _WebsiteLinks(BaseModel):
    links: list[WebsiteLink]


_WEBSITE_LINKS_SYSTEM_PROMPT = """
You are provided with a list of links found on a webpage.
You are able to decide which of the links would be most relevant to include in a brochure about the company,
such as links to an About page, or a Company page, or Careers/Jobs pages.
You should respond in JSON as in this example:

{
    "links": [
        {"type": "about page", "url": "https://full.url/goes/here/about"},
        {"type": "careers page", "url": "https://another.full.url/careers"}
    ]
}"""


def _build_website_links_user_prompt(url: str, links: list[str]) -> str:
    return f"""
    Here is the list of links on the website {url} -
    Please decide which of these are relevant web links for a brochure about the company,
    respond with the full https URL in JSON format.
    Do not include Terms of Service, Privacy, email links.

    Links:
    {"\n".join(links)}
    """


def select_website_relevant_links(client: OpenAI, model: str, url: str, links: list[str]) -> list[WebsiteLink]:
    user_prompt = _build_website_links_user_prompt(url, links)
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": _WEBSITE_LINKS_SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

    response = client.chat.completions.create(
        model=model, reasoning_effort="none", messages=messages, response_format={"type": "json_object"}
    )
    content = response.choices[0].message.content
    if not content:
        return []
    return _WebsiteLinks.model_validate_json(content).links
