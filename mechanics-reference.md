# BattleTech HBS — Коротка довідка механік

## Статус ефекти (DR = damage reduction)

| Статус | DR | Звідки |
|--------|-----|--------|
| Cover | 20% (→40% з Bulwark) | Ліс, будівлі |
| Guarded | 20% (→40% з Bulwark) | Brace action |
| Entrenched | -50% stability dmg | Brace / Sure Footing при ходьбі |
| Evasive | -10% шанс влучити на pip | Рух |
| Unsteady | втрачає всі evasion pips, не може спринтувати | Stability > порогу |
| Prone | всі атаки стають called shot | Stability повна |
| Shutdown | нерухома ціль, втрачає всі DR | Heat повне |

**Inspire (morale full):** атаки ігнорують cover + guarded + evasive.

---

## Evasion

- Кожен pip = -10% шанс влучити
- Sensor Lock = -2 pips
- Будь-який обстріл = -1 pip
- Melee = знімає всі pips
- Unsteady = знімає всі pips
- Максимум 6 pips (з Piloting 6: +1, Piloting 10: +2)

---

## Навички — пасивні бонуси по рівнях

| Рівень | Gunnery | Piloting | Guts | Tactics |
|--------|---------|----------|------|---------|
| 4 | +10% hit | +10% melee, +1 unsteady threshold | -20% смерть, +1 hp | -1 indirect fire |
| 5 | +12.5% hit, **Multi-Target** | +12.5% melee, **Sure Footing** | -25% смерть, -1 recoil, **Bulwark** | -45m min range, **Sensor Lock** |
| 6 | +15% hit | +15% melee, +1 hit def | -30% смерть, **+15 overheat threshold** | Called shot bonus |
| 7 | +17.5% hit | +17.5% melee, +20% sprint | -35% смерть, +2 hp | -2 indirect fire |
| 8 | +20% hit, **Breaching Shot** | +20% melee, **Ace Pilot** | -40% смерть, -2 recoil, **Coolant Vent** | -90m min range, **Master Tactician** |
| 9 | +22.5% hit | +22.5% melee, +2 unsteady threshold | -45% смерть, **+30 overheat threshold** | **Called Shot Mastery (35% голова)** |

---

## Здібності — ключові правила

**Breaching Shot** — ТІЛЬКИ якщо стріляє 1 ствол по цілі. Залп деактивує.
- З Multi-Target: 1 ствол на кожну з 3 цілей = Breaching Shot на всіх трьох ✓
- Без Multi-Target: стріляй тільки 1 зброєю → вся зброя у залпі = не працює

**Bulwark** — активний тільки в COVER або GUARDED (не від нерухомості самої по собі).

**Sensor Lock** — знімає 2 evasion + дає Sensors Impaired (ворог -точність). Не можна стріляти в той самий хід.

**Master Tactician** — +1 ініціатива всьому лансу. При однаковій фазі — гравець вибирає порядок ходів.

**Coolant Vent** — знімає 50 heat. Потім +8 heat/хід на 3 ходи. Cooldown 4 ходи.

**Sure Footing** — +1 evasion pip при русі (може перевищувати максимум). Ходьба без спринту/джампу = Entrenched.

---

## Stability (knockdown)

| Клас | Unsteady | Knockdown |
|------|----------|-----------|
| Light | 41 | 61→81 |
| Medium | 53 | 79→105 |
| Heavy | 65 | 97→129 |
| Assault | 82 | 123→162 |

Мех **мусить стати Unsteady спочатку** — потім наступний хіт дає Knockdown.
Prone ціль = called shot для всього лансу без Precision Strike.

---

## Heat

- Heat bar = 100
- > 50% = ризик структурного пошкодження
- 100% = Shutdown (нерухомий, втрачає всі DR)
- Базове розсіювання: 30/хід + 3/хід за кожен heat sink

| Зброя | Heat |
|-------|------|
| PPC | 35 |
| Large Laser | 18 |
| ER Large Laser | 25 |
| Medium Laser | 8 |
| LRM-20 | ~14 |
| SRM-6 | ~12 |
| Inferno (per hit) | 15 |

---

## Headshot механіка

1. **Roll 1:** to-hit vs mех (модифікується точністю, evasion, cover)
2. **Roll 2:** called shot розподіл — з Tactics 9 + Marauder Lance Command Mod = **35% голова**

Breaching Shot на Roll 1: ігнорує cover/guarded penalty та їх DR.
Precision Strike (+20% точності) = покращує Roll 1, не Roll 2.

Голова HP по класах: Light ~39 | Medium ~52 | Heavy ~61 | Assault ~78
