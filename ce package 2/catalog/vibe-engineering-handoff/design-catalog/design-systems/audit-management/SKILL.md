---
name: audit-management-skill
description: |
  Product Experience Skill for Audit Management. Generates connected product screens
  using the audit-management design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "audit"
  - "compliance"
  - "governance"
  - "management"
  - "risk"
od:
  mode: prototype
  surface: app
  scenario: Governance
  design_system:
    requires: true
    recommended:
      - audit-management
  artifact_kinds:
    - audit schedule
    - findings register
    - risk matrix
    - evidence panel
    - audit report
  themes: ["default", "enterprise", "grc", "compliance"]
  example_prompt: |
    Generate a Audit Management experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: audit-management. Accent: #1034A6.
---

# Audit Management Skill

> **Tagline:** Every risk tracked. Every audit closed.
> **Category:** Governance
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Audit card
- Finding row
- Risk matrix
- Evidence panel

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #1034A6          /* primary CTAs, active states, max 2/viewport */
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

Egyptian Blue `#1034A6` for primary actions and active nav. Finding severities: Critical=red, High=amber, Medium=yellow, Low=green — regulatory conventions, never override.

## Typography rules

Inter. Mono for audit IDs, finding IDs, control codes, dates, and remediation deadlines.

## Layout

Density: **compact**. Compact density. Audit list: sortable table. Finding detail: full-width with evidence panel.

## Workflow

1. Load design system `audit-management` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: audit schedule, findings register, risk matrix, evidence panel.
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

- Show severity as text + colour + icon always. Remediation due date on every finding.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never using custom severity names — stick to Critical/High/Medium/Low. Hiding audit trail.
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
