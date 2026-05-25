---
name: procurement-ds-skill
description: |
  Product Experience Skill for Procurement DS. Generates connected product screens
  using the procurement-ds design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "enterprise"
  - "procurement"
  - "purchasing"
  - "supply chain"
  - "vendor management"
od:
  mode: prototype
  surface: app
  scenario: Procurement
  design_system:
    requires: true
    recommended:
      - procurement-ds
  artifact_kinds:
    - approval queue
    - purchase orders
    - vendor comparison
    - spend analytics
    - contract lifecycle
  themes: ["default", "direct", "indirect", "strategic"]
  example_prompt: |
    Generate a Procurement DS experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: procurement-ds. Accent: #1034A6.
---

# Procurement DS Skill

> **Tagline:** Spend smart. Source better. Deliver value.
> **Category:** Procurement
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Purchase order
- Vendor row
- RFQ comparison
- Approval card
- Spend by category

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #1034A6          /* primary CTAs, active states, max 2/viewport */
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

**Egyptian Blue `#1034A6`** — primary actions, active states, spend charts.
**Approval states:** `--approved` green, `--pending` amber, `--rejected` red-tint.
**Spend analysis:** `--spend-highlight` azure tint for selected categories.

## Typography rules

Inter throughout. JetBrains Mono for: PO numbers, RFQ IDs, contract numbers,
all spend amounts, price comparisons, quantities, and supplier codes.

## Layout

Density: **compact**. Compact density. Approval queue: priority-sorted, 44px rows.
Spend analytics: 2-up chart grid. Vendor comparison: sortable table.

## Workflow

1. Load design system `procurement-ds` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: approval queue, purchase orders, vendor comparison, spend analytics.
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

- Show budget remaining alongside every approval request.
- All spend figures in mono, right-aligned, with currency symbol.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never hide approval history — audit trails are mandatory in procurement.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Professional, precise. "PO approved — £48,200 committed to Meridian Supplies."
RFQ: "3 of 5 vendors responded. Deadline: 2026-05-28."

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
