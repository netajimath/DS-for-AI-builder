# StayHaven — USAGE.md

## In one sentence
Short-term rental marketplace: search, listing detail, host management.

## Read order
1. `tokens.css` — embed `:root` first
2. `DESIGN.md` §2 Color, §5 Components
3. `components.html` — copy patterns directly

## Artifact kinds
- property search
- listing detail
- booking flow
- host dashboard
- trip list

## Token highlights
- **Brand**: `var(--brand)` = `#CC5500`
- **Mono rule**: `font-family: var(--font-mono)` on prices, confirmation codes, dates
- **Status**: always use the full triplet `--ok-fg/bg/bd`, etc.

## Dos
- Keep `--brand` to ≤ 3 appearances per viewport
- Use `--bg-sunken` for secondary card backgrounds
- Apply `--shadow-1` on all card surfaces

## Avoids
- clinical spacing; lean towards generous padding and warm tones
- Never hardcode hex colours
- Never mix two systems' token files
