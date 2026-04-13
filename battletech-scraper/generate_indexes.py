#!/usr/bin/env python3
"""
Generate summary index files for each BattleTech knowledge base category.
Reads frontmatter from all .md files and produces concise index tables.
"""

import os
import re
import glob

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")


def parse_frontmatter(path: str) -> dict:
    """Extract YAML frontmatter fields from a markdown file."""
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return {}

    data = {}
    for line in match.group(1).splitlines():
        m = re.match(r'^(\w+):\s*(.*)\s*$', line)
        if m:
            val = m.group(2).strip()
            if val.startswith('"') and val.endswith('"'):
                val = val[1:-1]
            data[m.group(1)] = val
    return data


def get_description_snippet(path: str, max_chars: int = 120) -> str:
    """Get first sentence from the Description section of a file."""
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    m = re.search(r'## Description\n+(.+?)(?:\n\n|\Z)', content, re.DOTALL)
    if m:
        text = re.sub(r'\s+', ' ', m.group(1)).strip()
        if len(text) > max_chars:
            text = text[:max_chars].rsplit(' ', 1)[0] + '...'
        return text
    return ''


def get_strategy_snippet(path: str, max_chars: int = 120) -> str:
    """Get first bullet from the Strategy section of a mech file."""
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    m = re.search(r'## Strategy\n+(- .+?)(?:\n- |\n\n|\Z)', content, re.DOTALL)
    if m:
        text = re.sub(r'\s+', ' ', m.group(1)).strip().lstrip('- ')
        if len(text) > max_chars:
            text = text[:max_chars].rsplit(' ', 1)[0] + '...'
        return text
    return ''


# ─────────────────────────────────────────────
# MECHS
# ─────────────────────────────────────────────

def build_mechs_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "mechs", "*.md")))
    # skip the overview file
    files = [f for f in files if os.path.basename(f) != 'battlemechs.md']

    rows_by_class = {}
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue

        cls = fm.get('class', '?')
        tonnage_raw = fm.get('tonnage', '?')
        # Extract just the numeric tonnage for sorting
        tons_match = re.match(r'(\d+)', tonnage_raw)
        tons = int(tons_match.group(1)) if tons_match else 0

        row = {
            'title': fm.get('title', '?'),
            'file': os.path.basename(path),
            'class': cls,
            'tons': tons,
            'tonnage': tonnage_raw.split(' ')[0],  # just "75 t" → "75 t"
            'role': fm.get('stock_role', '—'),
            'speed': fm.get('speed', '—'),
            'melee': fm.get('melee', '—').split(' ')[0],
            'cost': fm.get('cost', '—'),
        }
        rows_by_class.setdefault(cls, []).append(row)

    # Sort within class by tonnage
    class_order = ['Light', 'Medium', 'Heavy', 'Assault']
    lines = [
        '# BattleMechs Index\n\n',
        'Quick reference for all BattleMechs. See individual files in `mechs/` for full stats, loadouts, and strategy.\n\n',
    ]

    for cls in class_order:
        if cls not in rows_by_class:
            continue
        rows = sorted(rows_by_class[cls], key=lambda r: (r['tons'], r['title']))
        lines.append(f'## {cls}\n\n')
        lines.append('| Mech | Tons | Role | Speed | Melee | Cost |\n')
        lines.append('|------|------|------|-------|-------|------|\n')
        for r in rows:
            fname = r['file'].replace('.md', '')
            lines.append(
                f"| [{r['title']}]({fname}.md) | {r['tonnage']} | {r['role']} | {r['speed']} | {r['melee']} | {r['cost']} |\n"
            )
        lines.append('\n')

    out_path = os.path.join(OUTPUT_DIR, "mechs", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  mechs/_index.md ({len(files)} mechs)")


# ─────────────────────────────────────────────
# MECHWARRIORS
# ─────────────────────────────────────────────

def build_mechwarriors_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "mechwarriors", "*.md")))
    files = [f for f in files if os.path.basename(f) != 'morale.md']

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue

        # Gunnery/piloting lower = better in BattleTech
        try:
            g = int(fm.get('gunnery', '9'))
            p = int(fm.get('piloting', '9'))
        except ValueError:
            g, p = 9, 9

        abilities = fm.get('abilities', '—')
        if abilities in ('', ']', '—'):
            abilities = '—'
        elif len(abilities) > 60:
            abilities = abilities[:60].rsplit(' ', 1)[0] + '...'
        key_abilities = abilities

        rows.append({
            'callsign': fm.get('title', '?'),
            'file': os.path.basename(path),
            'full_name': fm.get('full_name', '—'),
            'gender': fm.get('gender', '—'),
            'gunnery': g,
            'piloting': p,
            'guts': fm.get('guts', '—'),
            'tactics': fm.get('tactics', '—'),
            'abilities': key_abilities,
        })

    # Sort by gunnery, then piloting (lower is better)
    rows.sort(key=lambda r: (r['gunnery'], r['piloting'], r['callsign']))

    lines = [
        '# MechWarriors Index\n\n',
        'Quick reference for all MechWarriors. Lower Gunnery/Piloting numbers = better skill.\n',
        'See individual files in `mechwarriors/` for full bios and abilities.\n\n',
        '| Callsign | Full Name | G | P | Guts | Tact | Key Abilities |\n',
        '|----------|-----------|---|---|------|------|---------------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(
            f"| [{r['callsign']}]({fname}.md) | {r['full_name']} | {r['gunnery']} | {r['piloting']} | {r['guts']} | {r['tactics']} | {r['abilities']} |\n"
        )

    out_path = os.path.join(OUTPUT_DIR, "mechwarriors", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  mechwarriors/_index.md ({len(rows)} pilots)")


# ─────────────────────────────────────────────
# STAR SYSTEMS
# ─────────────────────────────────────────────

def build_star_systems_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "star_systems", "*.md")))

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'climate': fm.get('climate', '—'),
            'controller': fm.get('controller', '—'),
            'employers': fm.get('employers', '—'),
            'targets': fm.get('targets', '—'),
            'jump': fm.get('jump_distance', '—'),
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# Star Systems Index\n\n',
        'Quick reference for all star systems in the Aurigan Reach.\n',
        'See individual files in `star_systems/` for shops, descriptions, and interactions.\n\n',
        '| System | Climate | Controller | Employers | Targets | Jump |\n',
        '|--------|---------|------------|-----------|---------|------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(
            f"| [{r['name']}]({fname}.md) | {r['climate']} | {r['controller']} | {r['employers']} | {r['targets']} | {r['jump']} |\n"
        )

    out_path = os.path.join(OUTPUT_DIR, "star_systems", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  star_systems/_index.md ({len(rows)} systems)")


# ─────────────────────────────────────────────
# VEHICLES
# ─────────────────────────────────────────────

def build_vehicles_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "vehicles", "*.md")))
    files = [f for f in files if os.path.basename(f) != 'vehicles.md']

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue

        desc = get_description_snippet(path, 100)

        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'class': fm.get('class', '—'),
            'tonnage': fm.get('tonnage', '—'),
            'speed': fm.get('speed', '—'),
            'desc': desc,
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# Vehicles Index\n\n',
        'Quick reference for all combat vehicles. See individual files in `vehicles/` for full stats.\n\n',
        '| Vehicle | Class | Tons | Speed | Notes |\n',
        '|---------|-------|------|-------|-------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(
            f"| [{r['name']}]({fname}.md) | {r['class']} | {r['tonnage']} | {r['speed']} | {r['desc']} |\n"
        )

    out_path = os.path.join(OUTPUT_DIR, "vehicles", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  vehicles/_index.md ({len(rows)} vehicles)")


# ─────────────────────────────────────────────
# FACTIONS
# ─────────────────────────────────────────────

def build_factions_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "factions", "*.md")))

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        desc = get_description_snippet(path, 150)
        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'desc': desc,
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# Factions Index\n\n',
        'See individual files in `factions/` for full lore and details.\n\n',
        '| Faction | Description |\n',
        '|---------|-------------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(f"| [{r['name']}]({fname}.md) | {r['desc']} |\n")

    out_path = os.path.join(OUTPUT_DIR, "factions", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  factions/_index.md ({len(rows)} factions)")


# ─────────────────────────────────────────────
# WEAPONS
# ─────────────────────────────────────────────

def build_weapons_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "weapons", "*.md")))
    files = [f for f in files if os.path.basename(f) != 'weapons.md']

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        desc = get_description_snippet(path, 150)
        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'desc': desc,
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# Weapons Index\n\n',
        'See individual files in `weapons/` for full stat tables and details.\n\n',
        '| Article | Description |\n',
        '|---------|-------------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(f"| [{r['name']}]({fname}.md) | {r['desc']} |\n")

    out_path = os.path.join(OUTPUT_DIR, "weapons", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  weapons/_index.md ({len(rows)} articles)")


# ─────────────────────────────────────────────
# CAMPAIGN
# ─────────────────────────────────────────────

def build_campaign_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "campaign", "*.md")))

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'type': fm.get('type', '—'),
            'environment': fm.get('environment', '—'),
            'opposition': fm.get('opposition', '—'),
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# Campaign Missions Index\n\n',
        'See individual files in `campaign/` for objectives, opposition, and rewards.\n\n',
        '| Mission | Type | Environment | Opposition |\n',
        '|---------|------|-------------|------------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        opposition = r['opposition']
        if len(opposition) > 80:
            opposition = opposition[:80].rsplit(' ', 1)[0] + '...'
        lines.append(f"| [{r['name']}]({fname}.md) | {r['type']} | {r['environment']} | {opposition} |\n")

    out_path = os.path.join(OUTPUT_DIR, "campaign", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  campaign/_index.md ({len(rows)} missions)")


# ─────────────────────────────────────────────
# CAMPAIGN GENERAL
# ─────────────────────────────────────────────

def build_campaign_general_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "campaign_general", "*.md")))

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        desc = get_description_snippet(path, 150)
        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'desc': desc,
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# Campaign General Index\n\n',
        'See individual files in `campaign_general/` for details.\n\n',
        '| Article | Description |\n',
        '|---------|-------------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(f"| [{r['name']}]({fname}.md) | {r['desc']} |\n")

    out_path = os.path.join(OUTPUT_DIR, "campaign_general", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  campaign_general/_index.md ({len(rows)} articles)")


# ─────────────────────────────────────────────
# CHARACTERS
# ─────────────────────────────────────────────

def build_characters_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "characters", "*.md")))
    files = [f for f in files if os.path.basename(f) != 'characters.md']

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'gender': fm.get('gender', '—'),
            'age': fm.get('age', '—'),
            'home': fm.get('home_system', '—'),
            'ancestry': fm.get('ancestry', '—'),
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# Characters Index\n\n',
        'See individual files in `characters/` for full bios.\n\n',
        '| Name | Gender | Age | Home System | Ancestry |\n',
        '|------|--------|-----|-------------|----------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(f"| [{r['name']}]({fname}.md) | {r['gender']} | {r['age']} | {r['home']} | {r['ancestry']} |\n")

    out_path = os.path.join(OUTPUT_DIR, "characters", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  characters/_index.md ({len(rows)} characters)")


# ─────────────────────────────────────────────
# BATTLEMECH COMPONENTS
# ─────────────────────────────────────────────

def build_battlemech_components_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "battlemech_components", "*.md")))
    files = [f for f in files if os.path.basename(f) != 'battlemech-components.md']

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        desc = get_description_snippet(path, 150)
        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'desc': desc,
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# BattleMech Components Index\n\n',
        'See individual files in `battlemech_components/` for full details.\n\n',
        '| Component | Description |\n',
        '|-----------|-------------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(f"| [{r['name']}]({fname}.md) | {r['desc']} |\n")

    out_path = os.path.join(OUTPUT_DIR, "battlemech_components", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  battlemech_components/_index.md ({len(rows)} components)")


# ─────────────────────────────────────────────
# GAMEPLAY
# ─────────────────────────────────────────────

def build_gameplay_index():
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "gameplay", "*.md")))

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        desc = get_description_snippet(path, 150)
        rows.append({
            'name': fm.get('title', '?'),
            'file': os.path.basename(path),
            'desc': desc,
        })

    rows.sort(key=lambda r: r['name'])

    lines = [
        '# Gameplay Index\n\n',
        'See individual files in `gameplay/` for full details.\n\n',
        '| Article | Description |\n',
        '|---------|-------------|\n',
    ]

    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(f"| [{r['name']}]({fname}.md) | {r['desc']} |\n")

    out_path = os.path.join(OUTPUT_DIR, "gameplay", "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  gameplay/_index.md ({len(rows)} articles)")


def build_simple_index(folder: str, title: str, link_prefix: str = ""):
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, folder, "*.md")))
    files = [f for f in files if os.path.basename(f) != '_index.md']

    rows = []
    for path in files:
        fm = parse_frontmatter(path)
        if not fm.get('title'):
            continue
        desc = get_description_snippet(path, 150)
        rows.append({'name': fm.get('title', '?'), 'file': os.path.basename(path), 'desc': desc})

    rows.sort(key=lambda r: r['name'])

    lines = [f'# {title}\n\n', '| Article | Description |\n', '|---------|-------------|\n']
    for r in rows:
        fname = r['file'].replace('.md', '')
        lines.append(f"| [{r['name']}]({fname}.md) | {r['desc']} |\n")

    out_path = os.path.join(OUTPUT_DIR, folder, "_index.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f"  {folder}/_index.md ({len(rows)} articles)")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("Generating indexes...")
    build_mechs_index()
    build_mechwarriors_index()
    build_star_systems_index()
    build_vehicles_index()
    build_factions_index()
    build_weapons_index()
    build_campaign_index()
    build_campaign_general_index()
    build_characters_index()
    build_battlemech_components_index()
    build_gameplay_index()
    build_simple_index("skills", "Skills Index")
    print("Done.")
