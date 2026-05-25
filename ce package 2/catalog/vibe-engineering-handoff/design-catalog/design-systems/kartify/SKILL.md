---
name: kartify-skill
description: |
  Product Experience Skill for Kartify. Generates connected product screens
  using the kartify design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "analytics"
  - "commerce"
  - "data dense"
  - "ecommerce"
  - "kartify"
  - "merchant"
od:
  mode: prototype
  surface: app
  scenario: Commerce
  design_system:
    requires: true
    recommended:
      - kartify
  artifact_kinds:
    - merchant dashboard
    - orders table
    - product listing
    - analytics page
    - store settings
  themes: ["default", "navy", "orange", "green"]
  example_prompt: |
    Generate a Kartify experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: kartify. Accent: #0078C8.
---

# Kartify Skill

> **Tagline:** Your store. Your rules. Your brand.
> **Category:** Commerce
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Metric card
- Orders table
- Product card
- Revenue chart
- Store health bar

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #0078C8          /* primary CTAs, active states, max 2/viewport */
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

**Accent — Navy indigo `#2D4FD6`**  
Used on: primary CTAs, active nav item, link text, chart primary series.
Maximum 2 accent uses per visible screen section. Never on backgrounds
wider than a button or badge.

**Canvas — Slate `#F0F2F8`**  
The page background. Gives the white surface cards depth without the
harshness of a pure gray.

**Surface — White `#FFFFFF`** — all cards, data tables, panel

## Typography rules

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Section headings | Plus Jakarta Sans | 700 | Page titles, card headings |
| UI labels / nav | Plus Jakarta Sans | 500/600 | Navigation, column headers |
| Body / descriptions | Inter | 400 | Product descriptions, notes |
| Data / or

## Layout

Density: **compact**. - Sidebar: 220px, `--bg-surface` with 1px right border.
- Content: 24px padding, 16px card gaps.
- Data table rows: 44px height.
- Metric card strip: 4-up grid on desktop, 2-up tablet, 1-up mobile.

-

## Workflow

1. Load design system `kartify` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: merchant dashboard, orders table, product listing, analytics page.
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

- Make revenue figures the largest thing on any dashboard screen.
- Show trends (vs last period) next to every metric — absolute numbers alone are meaningless.
- Color-code inventory: ≥50% = ok (green), 10–49% = warn (amber), <10% = danger (red).
- Use mono for order IDs, SKUs, and API keys — always.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use `--brand` for revenue (that's `--success`). The accent is for actions, not data.
- Never show refunds in the same green as revenue — always red.
- Never round currency for display — merchants need exact figures.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Action-oriented, merchant-friendly. "Your store is live." Error: "Payment method missing — add one to publish." CTAs: "Add product" not "Create new product listing."

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
