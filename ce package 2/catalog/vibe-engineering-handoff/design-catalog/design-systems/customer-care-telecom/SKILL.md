---
name: customer-care-telecom-skill
description: |
  Product Experience Skill for Customer Care Telecom. Generates connected product screens
  using the customer-care-telecom design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "care"
  - "customer"
  - "support"
  - "telecom"
od:
  mode: prototype
  surface: app
  scenario: Telecom
  design_system:
    requires: true
    recommended:
      - customer-care-telecom
  artifact_kinds:
    - ticket queue
    - customer 360
    - call management
    - NPS dashboard
    - agent workspace
  themes: ["enterprise", "dark"]
  example_prompt: |
    Generate a Customer Care Telecom experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: customer-care-telecom. Accent: #1CA9C9.
---

# Customer Care Telecom Skill

> **Tagline:** Resolve faster. Care deeper.
> **Category:** Telecom
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Ticket queue
- Customer 360
- Call controls

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #1CA9C9          /* primary CTAs, active states, max 2/viewport */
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

Pacific Cyan `#1CA9C9` for primary actions, active call indicator. SLA breach: red. Escalated: amber.

## Typography rules

Inter. Mono for account numbers, ticket IDs, call durations, phone numbers, MSISDN.

## Layout

Density: **compact**. 3-column agent workspace: queue + active ticket + customer 360.

## Workflow

1. Load design system `customer-care-telecom` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: ticket queue, customer 360, call management, NPS dashboard.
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

- Show SLA timer on every open ticket. Customer account number in mono always.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never hiding SLA timers. Red for all escalations -- only for actual SLA breach.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Direct, professional, specific. Error messages name the problem and suggest the fix.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
