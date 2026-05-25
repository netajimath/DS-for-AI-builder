---
name: customer-support-skill
description: |
  Product Experience Skill for Customer Support. Generates connected product screens
  using the customer-support design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "csat"
  - "customer"
  - "helpdesk"
  - "support"
  - "tickets"
od:
  mode: prototype
  surface: app
  scenario: Support
  design_system:
    requires: true
    recommended:
      - customer-support
  artifact_kinds:
    - ticket queue
    - ticket detail
    - CSAT dashboard
    - knowledge base
    - SLA report
  themes: ["helpdesk", "enterprise"]
  example_prompt: |
    Generate a Customer Support experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: customer-support. Accent: #2A9FBF.
---

# Customer Support Skill

> **Tagline:** Every customer. Every time. Resolved.
> **Category:** Support
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Ticket row
- CSAT card
- KB search

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #2A9FBF          /* primary CTAs, active states, max 2/viewport */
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

Cerulean `#2A9FBF` for primary CTAs, resolved badge fill, CSAT ring.

## Typography rules

Inter. Mono for ticket IDs, customer IDs, response times.

## Layout

Density: **compact**. Compact. Ticket queue: priority-sorted. CSAT: ring + verbatim.

## Workflow

1. Load design system `customer-support` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: ticket queue, ticket detail, CSAT dashboard, knowledge base.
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

- SLA timer on every open ticket. CSAT score prominent on dashboard.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never hiding SLA timers. Ticket volume without CSAT context.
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
