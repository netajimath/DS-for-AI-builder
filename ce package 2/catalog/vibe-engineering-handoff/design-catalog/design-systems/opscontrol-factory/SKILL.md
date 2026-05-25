---
name: opscontrol-factory-skill
description: |
  Product Experience Skill for OPS Control Factory. Generates connected product screens
  using the opscontrol-factory design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "control"
  - "factory"
  - "manufacturing"
  - "ops"
  - "opscontrol"
  - "production"
od:
  mode: prototype
  surface: app
  scenario: Manufacturing
  design_system:
    requires: true
    recommended:
      - opscontrol-factory
  artifact_kinds:
    - production floor
    - machine status
    - OEE dashboard
    - quality inspection
    - maintenance
  themes: ["industrial", "alerts"]
  example_prompt: |
    Generate a OPS Control Factory experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: opscontrol-factory. Accent: #374151.
---

# OPS Control Factory Skill

> **Tagline:** Control the floor. Own the output.
> **Category:** Manufacturing
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Machine tile
- Production run
- OEE dashboard

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #374151          /* primary CTAs, active states, max 2/viewport */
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

Slate Gray `#374151` for structural elements. Machine running: green. Idle: amber. Fault: red.

## Typography rules

Inter. Mono for machine IDs, part numbers, production counts, OEE %, fault codes, cycle times.

## Layout

Density: **compact**. Compact, data-dense. Production line: horizontal status strip. Machine grid: status tiles.

## Workflow

1. Load design system `opscontrol-factory` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: production floor, machine status, OEE dashboard, quality inspection.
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

- OEE % as the primary KPI always prominent. Fault codes always in mono.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never color alone for machine status. Rounding production counts.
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
