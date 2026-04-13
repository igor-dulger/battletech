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
    {
        "name": "weapons",
        "url": "https://battletech.fandom.com/wiki/Category:Weapons",
        "pages": 50
    },
    {
        "name": "skills",
        "url": "https://battletech.fandom.com/wiki/Category:Skills",
        "pages": 10
    },
]

# Individual pages to scrape directly (not via category)
DIRECT_PAGES = [
    {"url": "https://battletech.fandom.com/wiki/Status_effects", "category": "gameplay"},
    {"url": "https://battletech.fandom.com/wiki/Combat", "category": "gameplay"},
    {"url": "https://battletech.fandom.com/wiki/Scouting", "category": "gameplay"},
    {"url": "https://battletech.fandom.com/wiki/Maneuver", "category": "gameplay"},
    {"url": "https://battletech.fandom.com/wiki/Abilities", "category": "gameplay"},
    {"url": "https://battletech.fandom.com/wiki/Morale", "category": "gameplay"},
    {"url": "https://battletech.fandom.com/wiki/How_to_Play_Guide_for_Battletech", "category": "gameplay"},
]

REQUEST_DELAY = 1.5  # seconds between requests
OUTPUT_DIR = "output"
ERRORS_LOG = "errors.log"
BASE_URL = "https://battletech.fandom.com"
