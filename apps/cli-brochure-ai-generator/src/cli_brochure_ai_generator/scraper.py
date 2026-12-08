from urllib.parse import urldefrag, urljoin

import requests
from bs4 import BeautifulSoup

_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
)
_HEADERS = {"User-Agent": _USER_AGENT}
_REQUEST_TIMEOUT_SECONDS = 10


def fetch_page(url: str) -> BeautifulSoup:
    """Download a page and parse it. Raises requests.RequestException on network or HTTP errors."""
    response = requests.get(url, headers=_HEADERS, timeout=_REQUEST_TIMEOUT_SECONDS)
    response.raise_for_status()
    return BeautifulSoup(response.content, "lxml")


def extract_links(doc: BeautifulSoup, base_url: str) -> list[str]:
    """Return unique absolute http(s) links, in page order, without #fragments."""
    hrefs = [el.get("href") for el in doc.find_all("a")]
    absolute_urls = [urldefrag(urljoin(base_url, href)).url for href in hrefs if isinstance(href, str) and href]
    web_urls = [link for link in absolute_urls if link.startswith(("http://", "https://"))]
    return list(dict.fromkeys(web_urls))


def extract_content(doc: BeautifulSoup, max_chars: int = 2_000) -> str:
    """Return the page title and visible body text.

    Note: this removes script/style/img/input tags from `doc`, so call extract_links first.
    """
    title = doc.title.get_text(strip=True) if doc.title else "No title found"
    body = ""

    if doc.body:
        for ignore in doc.body(["script", "style", "img", "input"]):
            ignore.decompose()
        body = doc.body.get_text(separator="\n", strip=True)

    return f"{title}\n\n{body}"[:max_chars]


def fetch_website_content(url: str, max_chars: int = 2_000) -> str:
    return extract_content(fetch_page(url), max_chars)
