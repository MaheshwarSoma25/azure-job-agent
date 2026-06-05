import requests
from bs4 import BeautifulSoup

def read_job_page(url):

    headers = {
        "User-Agent": (
            "Mozilla/5.0"
        )
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Remove scripts/styles
        for tag in soup(
            ["script", "style", "noscript"]
        ):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        return text

    except Exception as e:

        return str(e)