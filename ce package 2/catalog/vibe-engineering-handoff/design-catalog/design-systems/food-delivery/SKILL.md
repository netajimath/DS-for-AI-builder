---
name: food-delivery-skill
description: |
  Product Experience Skill for Food Delivery. Generates connected product screens
  using the food-delivery design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "consumer"
  - "delivery"
  - "food"
  - "mobile"
  - "restaurant"
od:
  mode: prototype
  surface: app
  scenario: Consumer
  design_system:
    requires: true
    recommended:
      - food-delivery
  artifact_kinds:
    - restaurant browse
    - menu ordering
    - order tracking
    - cart checkout
    - order history
  themes: ["default", "night", "premium", "veg"]
  example_prompt: |
    Generate a Food Delivery experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: food-delivery. Accent: #FF4500.
---

# Food Delivery Skill

> **Tagline:** Hot, fast, right to your door.
> **Category:** Consumer
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Restaurant card
- Food item
- Order status
- Cart bar

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #FF4500          /* primary CTAs, active states, max 2/viewport */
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

Flame Orange `#FF4500` for primary CTA and cart badge. Rating stars always gold — market convention.

## Typography rules

Inter. JetBrains Mono for ETAs and order IDs.

## Layout

Density: **compact**. Mobile-first. 2-up restaurant grid. Fixed cart bar at bottom.

## Workflow

1. Load design system `food-delivery` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: restaurant browse, menu ordering, order tracking, cart checkout.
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

- Show ETA and delivery fee on every restaurant card.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never red for out-of-stock — use neutral gray. Orange is appetite, not error.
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
