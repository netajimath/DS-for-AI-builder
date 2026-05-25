---
name: data-analytics-platform-skill
description: |
  Product Experience Skill for Data Analytics Platform. Generates connected product screens
  using the data-analytics-platform design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "analytics"
  - "bi"
  - "data"
  - "metrics"
  - "platform"
od:
  mode: prototype
  surface: app
  scenario: Analytics
  design_system:
    requires: true
    recommended:
      - data-analytics-platform
  artifact_kinds:
    - analytics dashboard
    - data explorer
    - report builder
    - query console
    - data catalog
  themes: ["dark", "ocean"]
  example_prompt: |
    Generate a Data Analytics Platform experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: data-analytics-platform. Accent: #7C3AED.
---

# Data Analytics Platform Skill

> **Tagline:** From raw data to clear decisions.
> **Category:** Analytics
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Metric card
- Chart panel
- Query result

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #7C3AED          /* primary CTAs, active states, max 2/viewport */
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

Vivid Violet `#7C3AED` for primary actions, chart primary series, explore CTAs.

## Typography rules

Inter for UI. Mono mandatory for all metric values, row counts, query times, percentages.

## Layout

Density: **compact**. Dashboard: metric strip + chart grid. Explore: full-width with sidebar filters.

## Workflow

1. Load design system `data-analytics-platform` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: analytics dashboard, data explorer, report builder, query console.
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

- Show row count and query time on every result. Delta vs previous period on every metric.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never rounding metric values. Hiding data freshness indicators.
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
