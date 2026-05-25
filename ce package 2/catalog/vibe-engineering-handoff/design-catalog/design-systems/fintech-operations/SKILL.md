---
name: fintech-operations-skill
description: |
  Product Experience Skill for Fintech Operations. Generates connected product screens
  using the fintech-operations design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "compliance"
  - "fintech"
  - "operations"
  - "risk"
  - "transactions"
od:
  mode: prototype
  surface: app
  scenario: Finance
  design_system:
    requires: true
    recommended:
      - fintech-operations
  artifact_kinds:
    - transaction monitor
    - risk dashboard
    - compliance checks
    - settlement report
    - AML alerts
  themes: ["dark", "banking"]
  example_prompt: |
    Generate a Fintech Operations experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: fintech-operations. Accent: #047857.
---

# Fintech Operations Skill

> **Tagline:** Move money. Manage risk. Stay compliant.
> **Category:** Finance
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Transaction row
- Settlement batch
- Compliance check

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #047857          /* primary CTAs, active states, max 2/viewport */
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

Dark Emerald `#047857` for primary actions, compliant status, settlement indicators.

## Typography rules

Inter. Mono mandatory for ALL transaction IDs, amounts, account numbers, and timestamps.

## Layout

Density: **compact**. Compact. Transaction monitor: real-time sortable table. Compliance: checklist. Risk: score matrix.

## Workflow

1. Load design system `fintech-operations` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: transaction monitor, risk dashboard, compliance checks, settlement report.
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

- Exact transaction amounts -- never round in fintech. Mono for ALL financial figures.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never rounding any financial figure. Hiding compliance failures.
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
