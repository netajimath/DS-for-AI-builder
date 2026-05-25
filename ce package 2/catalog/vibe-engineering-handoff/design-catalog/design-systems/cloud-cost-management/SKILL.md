---
name: cloud-cost-management-skill
description: |
  Product Experience Skill for Cloud Cost Management. Generates connected product screens
  using the cloud-cost-management design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "aws"
  - "azure"
  - "cloud"
  - "cost"
  - "finops"
  - "gcp"
  - "management"
od:
  mode: prototype
  surface: app
  scenario: FinOps
  design_system:
    requires: true
    recommended:
      - cloud-cost-management
  artifact_kinds:
    - cost dashboard
    - service breakdown
    - budget tracker
    - anomaly detection
    - savings report
  themes: ["default", "dark", "purple", "green"]
  example_prompt: |
    Generate a Cloud Cost Management experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: cloud-cost-management. Accent: #0078C8.
---

# Cloud Cost Management Skill

> **Tagline:** See your cloud spend. Own every dollar.
> **Category:** FinOps
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Cost KPI card
- Service breakdown
- Anomaly alert
- Budget tracker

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

Tech Blue `#0078C8` for primary actions and cost charts. Over budget: red tint. Under budget: green tint. Anomaly: amber tint.

## Typography rules

Inter for labels. JetBrains Mono mandatory for all cost figures, percentages, resource IDs, and account numbers.

## Layout

Density: **compact**. Compact. Cost summary: 4-up KPI strip. Service breakdown: sortable table. Trend: area chart.

## Workflow

1. Load design system `cloud-cost-management` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: cost dashboard, service breakdown, budget tracker, anomaly detection.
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

- Show exact cost figures — never round. Budget vs actual always paired. Savings prominent.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never rounding cost figures for display. Hiding resource IDs — cost attribution is the whole point.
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
