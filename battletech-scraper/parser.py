import re
from datetime import datetime, timezone

from bs4 import BeautifulSoup, Tag
from markdownify import markdownify as md


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text


def _extract_infobox(soup: BeautifulSoup) -> dict[str, str]:
    infobox = soup.select_one("aside.portable-infobox")
    if not infobox:
        return {}
    fields = {}
    for item in infobox.select("div.pi-item"):
        label_el = item.select_one("h3.pi-data-label, .pi-data-label")
        value_el = item.select_one("div.pi-data-value, .pi-data-value")
        if label_el and value_el:
            label = label_el.get_text(separator=" ", strip=True)
            value = value_el.get_text(separator=" ", strip=True)
            if label and value:
                # sanitize for YAML front matter
                key = re.sub(r"[^a-z0-9_]", "_", label.lower()).strip("_")
                fields[key] = value.replace("\n", " ")
    return fields


def _clean_body(soup: BeautifulSoup) -> str:
    body = soup.select_one("div.mw-parser-output")
    if not body:
        return ""

    # Remove unwanted elements
    for sel in [".navbox", ".toc", ".mw-editsection", ".reference", ".reflist", "figure", ".thumb"]:
        for el in body.select(sel):
            el.decompose()

    # Remove navbox tables (no class, but contain a "Battlemechs" header cell)
    for table in body.find_all("table"):
        if "Battlemechs" in table.get_text():
            table.decompose()

    # Convert to markdown
    raw_md = md(str(body), heading_style="ATX", bullets="-", strip=["a"])

    # Clean up excessive blank lines
    cleaned = re.sub(r"\n{3,}", "\n\n", raw_md)
    return cleaned.strip()


def parse_page(soup: BeautifulSoup, url: str, category: str) -> dict | None:
    """
    Parse a wiki article page into structured data.
    Returns dict with keys: title, slug, category, source_url, scraped_at, infobox, body.
    Returns None if the page looks invalid.
    """
    # Title — prefer the inner span if present, fall back to full h1 text
    title_el = soup.select_one("h1.page-header__title, #firstHeading")
    if not title_el:
        return None
    span = title_el.select_one("span.mw-page-title-main")
    title = (span or title_el).get_text(strip=True)
    if not title:
        return None

    slug = slugify(title)
    infobox = _extract_infobox(soup)
    body = _clean_body(soup)
    scraped_at = datetime.now(timezone.utc).isoformat()

    return {
        "title": title,
        "slug": slug,
        "category": category,
        "source_url": url,
        "scraped_at": scraped_at,
        "infobox": infobox,
        "body": body,
    }


def render_markdown(page: dict) -> str:
    """Render a parsed page dict to the final .md file content."""
    lines = ["---"]
    lines.append(f"title: {page['title']}")
    lines.append(f"category: {page['category']}")
    lines.append(f"source_url: {page['source_url']}")
    lines.append(f"scraped_at: {page['scraped_at']}")
    for k, v in page["infobox"].items():
        # Escape colons in values that could break YAML
        safe_v = v.replace('"', '\\"')
        lines.append(f'{k}: "{safe_v}"')
    lines.append("---")
    lines.append("")
    lines.append(f"# {page['title']}")
    lines.append("")
    lines.append(page["body"])
    return "\n".join(lines)
