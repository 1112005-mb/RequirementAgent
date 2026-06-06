from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


def _clean_text(value):
    return " ".join(value.split())


def _page_snapshot(url, timeout=10):
    response = requests.get(
        url,
        timeout=timeout,
        headers={"User-Agent": "RequirementAgent/1.0"},
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    title = _clean_text(soup.title.get_text(" ")) if soup.title else ""
    description_tag = soup.find("meta", attrs={"name": "description"})
    description = ""
    if description_tag and description_tag.get("content"):
        description = _clean_text(description_tag["content"])

    headings = [
        _clean_text(heading.get_text(" "))
        for heading in soup.find_all(["h1", "h2", "h3"])[:25]
        if _clean_text(heading.get_text(" "))
    ]
    links = []
    for link in soup.find_all("a", href=True):
        label = _clean_text(link.get_text(" "))
        href = link["href"]
        if label and len(label) <= 80:
            links.append({"label": label, "url": urljoin(url, href)})

    body_text = _clean_text(soup.get_text(" "))

    return {
        "url": url,
        "title": title,
        "description": description,
        "headings": headings,
        "links": links[:40],
        "text": body_text[:8000],
        "status": "success",
    }


def mcp_web_research(url):
    """
    MCP-style web research tool used by the Research Agent.

    In a Cursor demo this represents the external research capability that an
    MCP server would expose. The agent receives structured page evidence rather
    than a raw browser dump.
    """
    try:
        return _page_snapshot(url)
    except Exception as error:
        return {
            "url": url,
            "title": "",
            "description": "",
            "headings": [],
            "links": [],
            "text": "",
            "status": "failed",
            "error": str(error),
        }
