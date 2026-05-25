---
name: data-observability-skill
description: |
  Product Experience Skill for Data Observability. Generates connected product screens
  using the data-observability design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "data"
  - "data quality"
  - "dataops"
  - "observability"
  - "pipelines"
od:
  mode: prototype
  surface: app
  scenario: DataOps
  design_system:
    requires: true
    recommended:
      - data-observability
  artifact_kinds:
    - pipeline health
    - freshness monitor
    - quality rules
    - anomaly alerts
    - data lineage
  themes: ["dark", "violet"]
  example_prompt: |
    Generate a Data Observability experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: data-observability. Accent: #0E7490.
---

# Data Observability Skill

> **Tagline:** Know your data. Trust your pipeline.
> **Category:** DataOps
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Pipeline tile
- Freshness monitor
- Quality rule

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #0E7490          /* primary CTAs, active states, max 2/viewport */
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

Stormy Teal `#0E7490` for healthy indicators, primary actions. Pipeline: healthy=green, warn=amber, failed=red.

## Typography rules

Inter for labels. Mono for pipeline IDs, table names, row counts, freshness ages.

## Layout

Density: **compact**. Compact. Pipeline grid: status tiles. Freshness monitor: sortable table.

## Workflow

1. Load design system `data-observability` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: pipeline health, freshness monitor, quality rules, anomaly alerts.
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

- Show pipeline last run time in mono. Freshness age in exact minutes/hours.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never color alone for pipeline status. Hiding run duration.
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
