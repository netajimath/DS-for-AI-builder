---
name: commerce-marketplace-skill
description: |
  Product Experience Skill for Commerce Marketplace. Generates connected product screens
  using the commerce-marketplace design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "commerce"
  - "consumer"
  - "ecommerce"
  - "marketplace"
  - "retail"
od:
  mode: prototype
  surface: app
  scenario: Consumer
  design_system:
    requires: true
    recommended:
      - commerce-marketplace
  artifact_kinds:
    - product listing
    - product detail
    - cart checkout
    - order tracking
    - seller dashboard
  themes: ["default", "fashion", "tech", "home"]
  example_prompt: |
    Generate a Commerce Marketplace experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: commerce-marketplace. Accent: #9333EA.
---

# Commerce Marketplace Skill

> **Tagline:** Discover. Buy. Trust.
> **Category:** Consumer
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Product card
- Filter sidebar
- Trust signals
- Seller hub

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #9333EA          /* primary CTAs, active states, max 2/viewport */
--bg-page / --bg-surface / --bg-sunken / --bg-field
--text-primary / --text-secondary / --text-tertiary
--border / --border-subtle / --border-focus
--shadow-1 / --shadow-2 / --shadow-3
--radius-control: 6px / --radius-card: 10px / --radius-overlay: 16px
--font-mono: 'JetBrains Mono'   /* ALL numbers, IDs, codes, timestamps */
--ok-fg/#16a34a / --warn-fg/#d97706 / --err-fg/#dc2626
```
`--font-mono` is mandatory for all numeric data — no exceptions.

## Color rules

Vivid Purple `#9333EA` for CTAs, seller badges. Sale prices red (market convention). Stars gold.

## Typography rules

Inter. Mono for order IDs, SKUs, seller revenue metrics.

## Layout

Density: **compact**. PLP: filter sidebar + product grid. Trust signals near CTAs.

## Workflow

1. Load design system `commerce-marketplace` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: product listing, product detail, cart checkout, order tracking.
3. Build domain-specific components using only token variables.
4. Apply `--font-mono` to all numeric data, IDs, codes, and timestamps.
5. Validate: run status checks, ensure SLA/severity levels use text + color.
6. Apply responsive rules below for mobile adaptation.
7. Return: component HTML, token usage summary, sample data structure, engineering notes.

## Responsive rules

- **Desktop** — full layout: sidebar + main content, multi-column data tables, wide charts.
- **Tablet** — reduce secondary panels to drawers; stack 2-up cards to 1-up.
- **Mobile** — tables become card lists; sidebar becomes bottom-sheet nav; all touch targets ≥ 44px.

## Validation rules

- Show trust signals near every CTA. Sale prices in red (market convention).
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never brand purple for sale prices. Hiding seller identity from listings.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Clear, domain-appropriate, action-oriented. Specific error messages.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
