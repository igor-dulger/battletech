#!/usr/bin/env python3
"""CLI entrypoint for the BattleTech wiki scraper."""

import argparse
import os
import sys

from tqdm import tqdm

from config import CATEGORIES, DIRECT_PAGES, OUTPUT_DIR
from scraper import fetch, collect_category_links
from parser import parse_page, render_markdown, slugify


def output_path(category: str, slug: str) -> str:
    return os.path.join(OUTPUT_DIR, category, f"{slug}.md")


def scrape_url(url: str, category: str, resume: bool = False) -> str:
    """
    Scrape a single URL into the given category folder.
    Returns 'scraped', 'skipped', or 'failed'.
    """
    # Determine slug early for resume check (need title — do a quick fetch)
    # We fetch regardless; slug comes from parsed title.
    soup = fetch(url)
    if soup is None:
        return "failed"

    page = parse_page(soup, url, category)
    if page is None:
        print(f"  [skip] Could not parse: {url}")
        return "failed"

    path = output_path(category, page["slug"])

    if resume and os.path.exists(path):
        return "skipped"

    os.makedirs(os.path.dirname(path), exist_ok=True)
    content = render_markdown(page)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    return "scraped"


def scrape_category(cat: dict, limit: int | None = None, resume: bool = False) -> tuple[int, int, int]:
    name = cat["name"]
    url = cat["url"]
    print(f"\n[{name}] Collecting article links from {url} ...")
    links = collect_category_links(url)
    print(f"[{name}] Found {len(links)} articles.")

    if limit:
        links = links[:limit]

    scraped = failed = skipped = 0
    for link in tqdm(links, desc=name, unit="page"):
        result = scrape_url(link, name, resume=resume)
        if result == "scraped":
            scraped += 1
        elif result == "failed":
            failed += 1
        else:
            skipped += 1

    return scraped, failed, skipped


def main():
    parser = argparse.ArgumentParser(description="BattleTech Fandom wiki scraper")
    parser.add_argument("--category", help="Scrape a single category by name")
    parser.add_argument("--url", help="Scrape a single page URL")
    parser.add_argument("--limit", type=int, help="Max pages to scrape per category (for testing)")
    parser.add_argument("--resume", action="store_true", help="Skip already-saved files")
    args = parser.parse_args()

    total_scraped = total_failed = total_skipped = 0

    if args.url:
        category = args.category or "other"
        result = scrape_url(args.url, category, resume=args.resume)
        print(f"\nResult: {result}")
        return

    if args.category:
        cats = [c for c in CATEGORIES if c["name"] == args.category]
        if not cats:
            print(f"Unknown category '{args.category}'. Available: {[c['name'] for c in CATEGORIES]}")
            sys.exit(1)
    else:
        cats = CATEGORIES

    for cat in cats:
        s, f, sk = scrape_category(cat, limit=args.limit, resume=args.resume)
        total_scraped += s
        total_failed += f
        total_skipped += sk

    if not args.category and not args.url:
        print(f"\n[direct pages] Scraping {len(DIRECT_PAGES)} individual pages...")
        for page in DIRECT_PAGES:
            result = scrape_url(page["url"], page["category"], resume=args.resume)
            print(f"  {page['url'].split('/')[-1]}: {result}")
            if result == "scraped":
                total_scraped += 1
            elif result == "failed":
                total_failed += 1
            else:
                total_skipped += 1

    print(f"\n{'='*40}")
    print(f"Done. Scraped: {total_scraped}  Failed: {total_failed}  Skipped: {total_skipped}")
    if total_failed:
        print(f"Failed URLs logged to errors.log")


if __name__ == "__main__":
    main()
