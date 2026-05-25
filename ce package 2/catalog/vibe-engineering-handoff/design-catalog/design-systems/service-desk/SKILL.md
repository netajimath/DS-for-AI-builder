---
name: service-desk-skill
description: |
  Product Experience Skill for Service Desk. Generates connected product screens
  using the service-desk design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "desk"
  - "enterprise"
  - "helpdesk"
  - "incident"
  - "it services"
  - "itsm"
  - "service"
  - "sla"
od:
  mode: prototype
  surface: app
  scenario: ITSM
  design_system:
    requires: true
    recommended:
      - service-desk
  artifact_kinds:
    - ticket queue
    - incident command
    - change advisory
    - service catalog
    - CMDB browser
  themes: ["default", "dark", "enterprise", "green"]
  example_prompt: |
    Generate a Service Desk experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: service-desk. Accent: #0078C8.
---

# Service Desk Skill

> **Tagline:** Every issue resolved. Every SLA met.
> **Category:** ITSM
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Ticket row
- Incident card
- SLA timer
- Change record
- CMDB asset row

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #0078C8          /* primary CTAs, active states, max 2/viewport */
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

**Tech Blue `#0078C8`** — primary actions, active nav, SLA ring fill.
**SLA status:** `--sla-ok` green-tint when safe. `--sla-warn` amber when
< 30% SLA remaining. `--sla-breach` red when breached.
**Priority badges:** P1 red, P2 amber, P3 blue, P4 gray. These are IT
conventions — never override.

## Typography rules

Inter throughout. JetBrains Mono for: ticket IDs, CI identifiers, change
numbers, SLA timers, IP addresses, and timestamps.

## Layout

Density: **compact**. Compact density. Ticket queue: 44px rows with SLA timer right-aligned.
Sidebar: 220px with queue categories and counts. Kanban board: 4 columns.

## Workflow

1. Load design system `service-desk` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: ticket queue, incident command, change advisory, service catalog.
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

- Show SLA timer on every open ticket always. Make P1 impossible to miss.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use color alone for priority — always show "P1/P2/P3/P4" text label.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Action-oriented. "Assign to me" not "Click to reassign."
SLA: "2h 14m remaining" not "SLA will expire soon."
P1: "Major incident — P1 — all hands." Not "High priority issue."

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
