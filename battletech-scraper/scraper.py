import time
import logging
from datetime import datetime
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from config import BASE_URL, REQUEST_DELAY, ERRORS_LOG

logging.basicConfig(
    filename=ERRORS_LOG,
    level=logging.ERROR,
    format="%(asctime)s %(levelname)s %(message)s",
)

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Referer": "https://battletech.fandom.com/",
})


def fetch(url: str) -> BeautifulSoup | None:
    """Fetch a URL and return parsed BeautifulSoup, or None on failure."""
    try:
        resp = session.get(url, timeout=30)
        resp.raise_for_status()
        time.sleep(REQUEST_DELAY)
        return BeautifulSoup(resp.text, "html.parser")
    except requests.HTTPError as e:
        logging.error(f"HTTP {e.response.status_code} {url}")
        print(f"  [error] HTTP {e.response.status_code}: {url}")
    except Exception as e:
        logging.error(f"{type(e).__name__} {url}: {e}")
        print(f"  [error] {type(e).__name__}: {url}")
    return None


def collect_category_links(category_url: str, max_pages: int | None = None) -> list[str]:
    """
    Collect all article URLs from a category page, following pagination
    and recursing into subcategories.
    """
    visited_categories = set()
    article_links = []
    seen_articles = set()

    def _collect(url: str, page_count: list):
        if url in visited_categories:
            return
        visited_categories.add(url)

        label = url.split("/wiki/")[-1].replace("_", " ")
        print(f"  fetching {label} ...", flush=True)

        soup = fetch(url)
        if soup is None:
            return

        # Article and subcategory links are inside the content area
        content = (
            soup.find("div", id="mw-content-text")
            or soup.find("div", class_="mw-content-ltr")
        )
        if content is None:
            return

        before = len(article_links)

        for a in content.find_all("a", href=True):
            href = a["href"]
            if not href.startswith("/wiki/") or href.startswith("/wiki/Category:"):
                continue
            if ":" not in href[len("/wiki/"):]:
                full = urljoin(BASE_URL, href)
                if full not in seen_articles:
                    seen_articles.add(full)
                    article_links.append(full)

        found = len(article_links) - before
        print(f"  -> {found} articles (total: {len(article_links)})", flush=True)

        # Standard MediaWiki pagination: look for (next N) link
        mw_pages = soup.find(id="mw-pages")
        if mw_pages:
            for a in mw_pages.find_all("a", href=True):
                if "pagefrom=" in a["href"] and a.get_text(strip=True).startswith("next"):
                    page_count[0] += 1
                    if max_pages is None or page_count[0] <= max_pages:
                        _collect(urljoin(BASE_URL, a["href"]), page_count)
                    break

    _collect(category_url, [1])
    return article_links
