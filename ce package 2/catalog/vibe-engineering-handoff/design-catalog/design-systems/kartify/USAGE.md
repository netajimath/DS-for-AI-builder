# Kartify — USAGE.md

## In one sentence
Merchant e-commerce management: products, orders, inventory.

## Read order
1. `tokens.css` — embed `:root` first
2. `DESIGN.md` §2 Color, §5 Components
3. `components.html` — copy patterns directly

## Artifact kinds
- merchant dashboard
- product catalog
- order queue
- inventory
- analytics

## Token highlights
- **Brand**: `var(--brand)` = `#0078C8`
- **Mono rule**: `font-family: var(--font-mono)` on order IDs, SKUs, prices, stock levels
- **Status**: always use the full triplet `--ok-fg/bg/bd`, etc.

## Dos
- Keep `--brand` to ≤ 3 appearances per viewport
- Use `--bg-sunken` for secondary card backgrounds
- Apply `--shadow-1` on all card surfaces

## Avoids
- decorative gradients; use brand only on primary action
- Never hardcode hex colours
- Never mix two systems' token files
