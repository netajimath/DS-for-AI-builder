---
name: citizen-portal-skill
description: |
  Product Experience Skill for Citizen Portal. Generates connected product screens
  using the citizen-portal design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "accessibility"
  - "citizen"
  - "civic"
  - "forms"
  - "government"
  - "portal"
  - "public sector"
od:
  mode: prototype
  surface: app
  scenario: Government
  design_system:
    requires: true
    recommended:
      - citizen-portal
  artifact_kinds:
    - service directory
    - application form
    - status tracker
    - dashboard
    - public data
  themes: ["default", "council", "national", "healthcare"]
  example_prompt: |
    Generate a Citizen Portal experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: citizen-portal. Accent: #002366.
---

# Citizen Portal Skill

> **Tagline:** Public services, made simple.
> **Category:** Government
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Service card
- Multi-step form
- Application status

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #002366          /* primary CTAs, active states, max 2/viewport */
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

Navy Electric `#002366` for primary actions and nav. Services color-coded by type.

## Typography rules

Inter. Mono for reference numbers, application IDs, NI numbers, form codes.

## Layout

Density: **compact**. Single-column forms max 640px. Service directory 4-up grid. Step tracker vertical.

## Workflow

1. Load design system `citizen-portal` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: service directory, application form, status tracker, dashboard.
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

- Plain language always. Show progress on forms.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never unnecessary account creation barriers. Jargon without plain English.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Clear, domain-appropriate, action-oriented. Specific error messages.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
