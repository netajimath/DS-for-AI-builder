---
name: telemedicine-skill
description: |
  Product Experience Skill for Telemedicine. Generates connected product screens
  using the telemedicine design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "consumer"
  - "digital health"
  - "healthcare"
  - "telemedicine"
  - "virtual care"
od:
  mode: prototype
  surface: app
  scenario: Healthcare
  design_system:
    requires: true
    recommended:
      - telemedicine
  artifact_kinds:
    - appointment booking
    - video consult
    - prescription
    - health dashboard
    - specialist referral
  themes: ["default", "mental-health", "pediatric", "urgent-care"]
  example_prompt: |
    Generate a Telemedicine experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: telemedicine. Accent: #0E7490.
---

# Telemedicine Skill

> **Tagline:** Your doctor, wherever you are.
> **Category:** Healthcare
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Doctor card
- Video consult
- Health summary
- Prescription card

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

Stormy Teal `#0E7490` for availability, consult ring, primary CTAs. RX IDs always mono.

## Typography rules

Inter. Mono for patient IDs, RX IDs, vital measurements, consult duration timer.

## Layout

Density: **compact**. Doctor list single-column. Video consult dark canvas. Vitals summary card.

## Workflow

1. Load design system `telemedicine` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: appointment booking, video consult, prescription, health dashboard.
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

- Show wait time on every doctor card. Video controls always visible.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never animating vital readings. Large weight display — sensitive.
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
