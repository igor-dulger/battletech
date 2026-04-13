# BattleTech Knowledge Base

## На початку кожної бесіди прочитати

```
Read: /home/igor/Work/battletech/mechanics-reference.md
Read: /home/igor/Work/battletech/lance-build.md
```

`mechanics-reference.md` — компіляція ключових механік: статус ефекти, evasion, навички по рівнях, правила здібностей (Breaching Shot, Bulwark та ін.), stability/knockdown таблиці, heat, headshot механіка.

`lance-build.md` — фінальний білд лансу: ролі, мехи, пілоти, XP плани, тактика по фазах гри.

---

Scraped BattleTech wiki pages are in `battletech-scraper/output/`, organized by category:

- `mechs/` — BattleMech variants (Atlas, Marauder, etc.)
- `mechwarriors/` — MechWarrior characters
- `star_systems/` — Planets and star systems
- `factions/` — Houses, mercenaries, clans
- `vehicles/` — Non-mech combat vehicles
- `characters/` — Named characters
- `campaign/` — Campaign missions and story
- `campaign_general/` — General campaign info
- `battlemechs/` — General BattleMech articles
- `battlemech_components/` — Weapons, equipment
- `gameplay/` — Game mechanics

Each file is a Markdown document with YAML frontmatter (title, category, source URL, infobox stats) followed by the full wiki article text.

When the user asks about BattleTech lore, mechs, characters, factions, or systems:
1. Use Grep to search for relevant terms across the output directory
2. Read the matching files to get detailed info
3. Answer based on the file contents

Example: to find info about the Atlas, grep for "Atlas" in `battletech-scraper/output/mechs/`.

## Guides

Community guides are in `guides/`:

- `guides/headshot-guide.md` — Complete headshot lance guide: called shot methods, headshot math, weapon efficiency rankings (early/late game), Marauder builds (3R/3D/2R), other headshot mechs, support mechs (Inferno shutdown, LRM knockdown, TAG surgery)
- `guides/kerensky-guide.md` — Kerensky career guide: difficulty settings, 'Mech surgery (salvage maximization), money cycling, faction rep management (play both sides), star system travel strategy, benchmarks (7 days/system, 400 contracts, 2M C-Bills/contract), DLC notes
- `guides/getting-started-guide.md` — Comprehensive beginner guide: campaign/career/skirmish modes, battle phases, damage/stability/heat mechanics, all weapon types, movement/evasion, Resolve system (Vigilance + Precision Strike), salvage math, ship management (repair queue, travel times, stores, Black Market), mech customization rules
- `guides/shymer-guide.md` — Advanced comprehensive guide (patch 1.8): all 12 pilot role/ability combinations with assessments, lance compositions (balanced/artillery/rat pack), combat threat assessment + hit location manipulation, mech design theory (armor/jump/symmetry/weapons/heat/ammo), mercenary economics (running costs, pilot salary table, Argo costs), career scoring breakdown, salvage slider math (where to put it by difficulty + skull level)
- `guides/weapon-efficiency.md` — Рейтинг зброї: кг/дмг, тепло/дмг, стаб/т по всіх типах зброї; таблиці з набоями (1т і 2т); висновки по ролях (knockdown, headshot, DPS, evasion strip)
