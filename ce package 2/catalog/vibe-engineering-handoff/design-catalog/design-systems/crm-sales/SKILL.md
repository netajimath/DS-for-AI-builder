---
name: crm-sales-skill
description: |
  Product Experience Skill for CRM Sales. Generates connected product screens
  using the crm-sales design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "contacts"
  - "crm"
  - "pipeline"
  - "sales"
od:
  mode: prototype
  surface: app
  scenario: CRM
  design_system:
    requires: true
    recommended:
      - crm-sales
  artifact_kinds:
    - pipeline board
    - deal detail
    - contact profile
    - activity feed
    - quota
  themes: ["enterprise", "startup"]
  example_prompt: |
    Generate a CRM Sales experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: crm-sales. Accent: #0072BB.
---

# CRM Sales Skill

> **Tagline:** Close more. Chase less.
> **Category:** CRM
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Deal card
- Contact card
- Quota tracker

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #0072BB          /* primary CTAs, active states, max 2/viewport */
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

French Blue `#0072BB` for primary CTAs, active pipeline column, deal probability ring.

## Typography rules

Inter. Mono for deal values, quota figures, contact phone numbers, and dates.

## Layout

Density: **compact**. Pipeline as Kanban desktop, list mobile. Contact: avatar-large. Activity feed: chronological.

## Workflow

1. Load design system `crm-sales` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: pipeline board, deal detail, contact profile, activity feed.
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

- Probability ring on every deal card. Overdue follow-ups in amber.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never hiding deal value. Auto-closing deals without rep confirmation.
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
