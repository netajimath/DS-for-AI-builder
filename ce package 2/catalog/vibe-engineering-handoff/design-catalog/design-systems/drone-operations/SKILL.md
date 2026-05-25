---
name: drone-operations-skill
description: |
  Product Experience Skill for Drone Operations. Generates connected product screens
  using the drone-operations design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "autonomous"
  - "drone"
  - "drones"
  - "fleet"
  - "operations"
od:
  mode: prototype
  surface: app
  scenario: Operations
  design_system:
    requires: true
    recommended:
      - drone-operations
  artifact_kinds:
    - fleet overview
    - mission control
    - telemetry
    - maintenance log
    - route planning
  themes: ["dark", "military"]
  example_prompt: |
    Generate a Drone Operations experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: drone-operations. Accent: #1D6B78.
---

# Drone Operations Skill

> **Tagline:** Fly smart. Operate with precision.
> **Category:** Operations
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Drone card
- Mission status
- Telemetry

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #1D6B78          /* primary CTAs, active states, max 2/viewport */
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

Deep Teal `#1D6B78` for active drone indicators, mission progress. Battery low: red.

## Typography rules

Inter for labels. Mono for drone IDs, GPS coordinates, altitude, speed, battery %, mission IDs.

## Layout

Density: **compact**. Map-primary 60/40 split. Fleet panel with status tiles.

## Workflow

1. Load design system `drone-operations` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: fleet overview, mission control, telemetry, maintenance log.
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

- Battery % in red when <20%. GPS full precision in mono always.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never rounding GPS coordinates. Hiding low-battery warnings.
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
