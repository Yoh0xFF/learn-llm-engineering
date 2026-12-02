import requests
from bs4 import BeautifulSoup

user_agent = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
)
headers = {"User-Agent": user_agent}


def fetch_website_content(url: str) -> str:
    response = requests.get(url, headers=headers)
    doc = BeautifulSoup(response.content, "lxml")

    title = doc.title.string if doc.title else "Not title found"
    body = ""

    if doc.body:
        for ignore in doc.body(["script", "style", "img", "input"]):
            ignore.decompose()
        body = doc.body.get_text(separator="\n", strip=True)

    return f"{title}\n\n{body}"[:2_000]


def fetch_website_links(url: str) -> list[str]:
    response = requests.get(url, headers=headers)
    doc = BeautifulSoup(response.content, "lxml")

    links = [el.get("href") for el in doc.find_all("a")]
    links = [el for el in links if el and isinstance(el, str)]

    return links
