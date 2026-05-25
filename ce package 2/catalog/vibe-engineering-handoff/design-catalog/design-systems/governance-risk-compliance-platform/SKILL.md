---
name: governance-risk-compliance-platform-skill
description: |
  Product Experience Skill for GRC Platform. Generates connected product screens
  using the governance-risk-compliance-platform design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "compliance"
  - "governance"
  - "grc"
  - "platform"
  - "risk"
od:
  mode: prototype
  surface: app
  scenario: GRC
  design_system:
    requires: true
    recommended:
      - governance-risk-compliance-platform
  artifact_kinds:
    - risk register
    - control library
    - policy management
    - compliance dashboard
    - audit trail
  themes: ["default", "enterprise", "modern", "teal"]
  example_prompt: |
    Generate a GRC Platform experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: governance-risk-compliance-platform. Accent: #7F1D1D.
---

# GRC Platform Skill

> **Tagline:** Govern boldly. Risk wisely. Comply always.
> **Category:** GRC
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Risk card
- Control row
- Policy doc

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #7F1D1D          /* primary CTAs, active states, max 2/viewport */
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

Deep Crimson `#7F1D1D` for primary actions, risk severity ring. Risk: Critical=red, High=amber, Medium=yellow, Low=green -- never override.

## Typography rules

Inter. Mono for control IDs, policy references, risk IDs, and regulatory codes.

## Layout

Density: **compact**. Compact. Risk register: severity-sorted table. Control library: searchable list. Policy: document viewer.

## Workflow

1. Load design system `governance-risk-compliance-platform` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: risk register, control library, policy management, compliance dashboard.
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

- Show risk likelihood and impact separately. Control test date always visible.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never custom risk severity names. Hiding overdue control tests.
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
