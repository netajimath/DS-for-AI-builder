---
name: hrms-ds-skill
description: |
  Product Experience Skill for HRMS DS. Generates connected product screens
  using the hrms-ds design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "enterprise"
  - "hr"
  - "hrms"
  - "payroll"
  - "people"
  - "recruitment"
  - "workforce"
od:
  mode: prototype
  surface: app
  scenario: HR
  design_system:
    requires: true
    recommended:
      - hrms-ds
  artifact_kinds:
    - employee directory
    - leave management
    - payroll
    - performance review
    - recruitment pipeline
  themes: ["default", "corporate", "startup", "diversity"]
  example_prompt: |
    Generate a HRMS DS experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: hrms-ds. Accent: #00A36C.
---

# HRMS DS Skill

> **Tagline:** People first. Always.
> **Category:** HR
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Employee card
- Org chart node
- Leave request
- Payslip row
- Performance card

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #00A36C          /* primary CTAs, active states, max 2/viewport */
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

**Jade Green `#00A36C`** — primary CTAs, active nav, positive metrics.
**Onboarding:** `--onboarding` green tint. **Offboarding:** `--offboarding`
amber tint (leaving is neutral, not negative).
**Performance review:** `--review-bg` subtle blue — thoughtful and calm.

## Typography rules

Inter throughout. JetBrains Mono for: employee IDs, payroll figures,
tax codes, national insurance numbers, dates of birth (in HR context), and payslip amounts.

## Layout

Density: **compact**. Employee directory: card grid 3-up. Profile: sidebar + main content.
Payroll: compact table with right-aligned mono amounts.
Leave calendar: 7-column grid, team overlay view.

## Workflow

1. Load design system `hrms-ds` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: employee directory, leave management, payroll, performance review.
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

- Show employee photos throughout. People want to see faces.
- Right-align all payroll amounts. Show pay period prominently.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use red for departing employees — offboarding is neutral.
- Never hide payroll amounts — employees have a right to see their own pay clearly.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Warm, direct. "Welcome back, Sofia!" not "Session initiated."
Leave: "You have 8 days annual leave remaining." not "Remaining PTO balance: 8."
Performance: "Great progress on your Q2 goals." not "Revi

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
