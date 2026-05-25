---
name: account-management-suite-skill
description: |
  Product Experience Skill for Account Management Suite. Generates connected product screens
  using the account-management-suite design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "account"
  - "accounts"
  - "crm"
  - "enterprise"
  - "management"
  - "sales"
  - "suite"
od:
  mode: prototype
  surface: app
  scenario: CRM
  design_system:
    requires: true
    recommended:
      - account-management-suite
  artifact_kinds:
    - account dashboard
    - pipeline board
    - contact profile
    - deal detail
    - activity feed
  themes: ["default", "enterprise", "startup", "growth"]
  example_prompt: |
    Generate a Account Management Suite experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: account-management-suite. Accent: #2563EB.
---

# Account Management Suite Skill

> **Tagline:** Every account. Every relationship. Every detail.
> **Category:** CRM
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Account card
- Pipeline board
- Contact profile
- Activity timeline

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #2563EB          /* primary CTAs, active states, max 2/viewport */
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

Azure Blue `#2563EB` for primary CTAs, active pipeline stage, health score rings. Deal won: green. Deal lost: red. Overdue: amber warning.

## Typography rules

Inter. JetBrains Mono for deal values, ARR figures, account IDs, and dates in data contexts.

## Layout

Density: **compact**. Account list sidebar (left) + detail panel (right). Pipeline as Kanban. Contact card: avatar-forward.

## Workflow

1. Load design system `account-management-suite` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: account dashboard, pipeline board, contact profile, deal detail.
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

- Show ARR and deal value prominently in mono. Health score ring on every account card.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never showing pipeline in a flat table — use Kanban. Hiding last-contact date.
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
