Build me a Python web scraper for the BattleTech Fandom wiki (https://battletech.fandom.com/wiki) that saves every page as a clean Markdown (.md) file for use as an LLM knowledge base.

## Project structure
battletech-scraper/
├── scraper.py        # fetches pages, handles pagination
├── parser.py         # HTML → clean Markdown conversion
├── config.py         # categories list, settings, rate limits
├── run.py            # CLI entrypoint
├── errors.log        # failed URLs logged here
├── output/
│   ├── mechs/
│   ├── mechwarriors/
│   ├── factions/
│   ├── star_systems/
│   ├── vehicles/
│   ├── characters/
│   ├── campaign/
│   ├── gameplay/
│   └── other/
└── requirements.txt

## Tech stack
- Python 3.11+
- requests + BeautifulSoup4
- markdownify for HTML→Markdown
- tqdm for progress bars
- 1.5 second delay between requests

## IMPORTANT: Fandom returns 403 to basic requests
Always use this session setup in scraper.py:

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Referer": "https://battletech.fandom.com/",
})

## Exact category URLs to scrape (from config.py)
CATEGORIES = [
    {
        "name": "mechs",
        "url": "https://battletech.fandom.com/wiki/Category:Mechs",
        "pages": 113
    },
    {
        "name": "mechwarriors",
        "url": "https://battletech.fandom.com/wiki/Category:MechWarriors",
        "pages": 81
    },
    {
        "name": "star_systems",
        "url": "https://battletech.fandom.com/wiki/Category:Star_systems",
        "pages": 171
    },
    {
        "name": "factions",
        "url": "https://battletech.fandom.com/wiki/Category:Factions",
        "pages": 15
    },
    {
        "name": "vehicles",
        "url": "https://battletech.fandom.com/wiki/Category:Vehicles",
        "pages": 20
    },
    {
        "name": "characters",
        "url": "https://battletech.fandom.com/wiki/Category:Characters",
        "pages": 14
    },
    {
        "name": "campaign",
        "url": "https://battletech.fandom.com/wiki/Category:Battletech_campaign",
        "pages": 21
    },
    {
        "name": "campaign_general",
        "url": "https://battletech.fandom.com/wiki/Category:Campaign",
        "pages": 13
    },
    {
        "name": "battlemechs",
        "url": "https://battletech.fandom.com/wiki/Category:Battlemechs",
        "pages": 1
    },
    {
        "name": "battlemech_components",
        "url": "https://battletech.fandom.com/wiki/Category:Battlemech_components",
        "pages": 7
    },
    {
        "name": "gameplay",
        "url": "https://battletech.fandom.com/wiki/Category:Gameplay",
        "pages": 2
    },
]

## How to collect article links from a category page
Fandom category pages list articles inside:
  ul.category-page__members-for-char  (grouped by letter)
  or div.category-page__members
  
Each article link is an  tag inside .category-page__member-link
Also check for subcategory links (CategoryTreeItem) and recurse into them.
Handle pagination via the "Next page" link: a.category-page__pagination-next

## What to extract from each wiki article page
- Title: h1.page-header__title or #firstHeading
- Infobox: aside.portable-infobox — extract all 
 labels and 
 values as key:value pairs
- Body: div.mw-parser-output — convert to Markdown, strip: .navbox, .toc, .mw-editsection, .reference, .reflist, figure
- Sections: preserve ## and ### headings from 
 and 
 tags

## Output .md file format
---
title: {page title}
category: {category name}
source_url: {full URL}
scraped_at: {ISO timestamp}
{all infobox fields as key: value pairs}
---

# {page title}

{body in clean Markdown}

## Filename convention
Slugify the title: lowercase, spaces→hyphens, remove special chars
Example: "Atlas AS7-D" → "atlas-as7-d.md"
Save to output/{category_name}/{slug}.md

## CLI interface (run.py)
python run.py                          # scrape all 11 categories
python run.py --category mechs         # one category by name
python run.py --url URL                # single page
python run.py --limit 10               # first N pages only (for testing)
python run.py --resume                 # skip already-saved files

## Error handling
- Log failed URLs to errors.log with timestamp and HTTP status
- Never crash on a single page failure — catch exceptions and continue
- Print summary at end: X scraped, Y failed, Z skipped

## Build order
1. Start with config.py (categories list above)
2. Build the session + fetch logic in scraper.py
3. Test fetching ONE page: https://battletech.fandom.com/wiki/Atlas
4. Build parser.py to convert that page to Markdown
5. Check the output looks clean before running full categories
6. Add category link collector with pagination
7. Wire everything into run.py CLI
8. Run: python run.py --category mechs --limit 5 as final test

