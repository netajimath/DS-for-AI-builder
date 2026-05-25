---
name: trading-terminal-skill
description: |
  Product Experience Skill for Trading Terminal. Generates connected product screens
  using the trading-terminal design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "dark"
  - "data dense"
  - "finance"
  - "markets"
  - "terminal"
  - "trading"
od:
  mode: prototype
  surface: app-dark
  scenario: Finance
  design_system:
    requires: true
    recommended:
      - trading-terminal
  artifact_kinds:
    - trading dashboard
    - order management
    - position monitor
    - risk overview
    - market scanner
  themes: ["default", "light", "crypto", "fx"]
  example_prompt: |
    Generate a Trading Terminal experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: trading-terminal. Accent: #F59E0B.
---

# Trading Terminal Skill

> **Tagline:** Every tick counts.
> **Category:** Finance
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Price ticker
- Order book
- Position row
- Order ticket
- Chart

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #F59E0B          /* primary CTAs, active states, max 2/viewport */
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

**Amber `#F59E0B`** — active position, selected instrument, brand accent.
**Gain `#22C55E` on `#0A2A14`** — all positive P&L, bid prices, upticks.
**Loss `#EF4444` on `#2D0A0A`** — all negative P&L, ask prices, downticks.
These are market conventions. Never override.

## Typography rules

JetBrains Mono for ALL figures: prices, quantities, P&L, order IDs,
timestamps, percentages. No Inter in data cells. Inter only for labels
and navigation chrome.

## Layout

Density: **compact**. Ultra-compact: 32px data rows. 4 panels: watchlist (left), chart (center),
order book (right), positions (bottom). No whitespace wasted.

## Workflow

1. Load design system `trading-terminal` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: trading dashboard, order management, position monitor, risk overview.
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

- Flash prices on tick. Right-align ALL numeric columns.
- Show bid/ask spread explicitly between sides of the order book.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never animate the order book scrolling. Round prices — show full precision.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

No copy — this is a data instrument. Labels: terse abbreviations.
"Qty", "Avg", "MktCap", "Vol", "P&L", "ROI". Never spelled out in data cells.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
