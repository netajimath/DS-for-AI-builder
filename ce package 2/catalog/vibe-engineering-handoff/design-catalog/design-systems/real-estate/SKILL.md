---
name: real-estate-skill
description: |
  Product Experience Skill for Real Estate. Generates connected product screens
  using the real-estate design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "consumer"
  - "estate"
  - "housing"
  - "marketplace"
  - "property"
  - "real"
  - "real estate"
od:
  mode: prototype
  surface: app
  scenario: Consumer
  design_system:
    requires: true
    recommended:
      - real-estate
  artifact_kinds:
    - property search
    - listing detail
    - mortgage calculator
    - agent contact
    - tenant portal
  themes: ["default", "luxury", "commercial", "rental"]
  example_prompt: |
    Generate a Real Estate experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: real-estate. Accent: #228B22.
---

# Real Estate Skill

> **Tagline:** Find your place in the world.
> **Category:** Consumer
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Property card
- Map view
- Mortgage calculator
- Tenant portal

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #228B22          /* primary CTAs, active states, max 2/viewport */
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

Forest Green `#228B22` for price highlights and primary CTAs. Prices always tabular-nums.

## Typography rules

Inter. Mono for property prices, reference numbers, EPC codes, sq footage.

## Layout

Density: **compact**. Property card 2-up grid. Map + list split desktop. Mortgage calc centered.

## Workflow

1. Load design system `real-estate` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: property search, listing detail, mortgage calculator, agent contact.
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

- Show EPC rating. Total price including all fees. Square footage prominent.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never hiding stamp duty or fees until end of flow.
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
