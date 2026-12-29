
import requests
from bs4 import BeautifulSoup


def fetch_website_contents(url):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.content,
        "html.parser"
    )

    title = (
        soup.title.get_text(strip=True)
        if soup.title else "No title found"
    )

    if soup.body:

        for element in soup.body(
            ["script", "style", "img", "input", "nav", "footer"]
        ):
            element.decompose()

        text = soup.body.get_text(
            separator="\n",
            strip=True
        )

    else:
        text = ""

    return (title + "\n\n" + text)[:10000]
