# VALOR · FASHION SUPERHUMANS · Series One

A 40-card collectible set of sports-fashion superhumans, in the VALOR house style.
Every card is a champion: a sport, a type, an outfit from the house wardrobe, an
ability, four stats, a rarity - and a hidden word.

## Files

| File | What it is |
|---|---|
| `cards.html` | The full 40-card set - open in any browser, print-ready |
| `cards.json` | Structured card data (name, type, stats, fit, ability, hidden word) |
| `card-back.svg` | The shared card back (500×700) |
| `booster-pack.svg` | Foil booster wrapper artwork (600×1000) |
| `set-checklist.md` | All 40 with rarities and hidden words |
| `generate_cards.py` | Source - regenerates every file above |

## The system

- **8 types** - VOLT (track & speed), FLAME (court & heat), TIDE (water),
  STONE (field & strength), GALE (air & flight), IRON (combat),
  LUMEN (light & precision), SHADE (street).
- **Stats** - PWR, SPD, STY, FTH. SPIRIT is their average.
- **5 rarities** - ● Common (12), ◆ Rare (12), ★ Ultra holo (10),
  ✦ Legend holo (5), ✠ Secret (1 - #40, THE ARMORBEARER).
- **Card anatomy (Pokémon lineage)** - name, SPIRIT number, type chip, art
  window, THE FIT (the outfit), ABILITY, weakness/resist, stat bars,
  rarity + set number + hidden word.
- **Hidden word** - every card carries a verse reference. Look it up.

## Card art

The sigils are procedural vector heraldry: the VALOR sword-cross at centre,
the type's motif (lightning, flames, waves, mountains, wind, hexes, starburst,
nested squares), a tick bezel, orbit dots and a seeded variation per card -
so no two cards share the same emblem, and the whole set stays coherent.

## Rebuild

```bash
python3 generate_cards.py
```

Requires nothing but Python 3. The wordmark in the print pieces is reused from
`../valor-brand-pack/02-identity/logo-wordmark.svg` when present.
