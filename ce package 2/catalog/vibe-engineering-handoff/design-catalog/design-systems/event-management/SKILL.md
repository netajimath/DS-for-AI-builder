---
name: event-management-skill
description: |
  Product Experience Skill for Event Management. Generates connected product screens
  using the event-management design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "attendees"
  - "event"
  - "events"
  - "management"
  - "ticketing"
  - "venue"
od:
  mode: prototype
  surface: app
  scenario: Events
  design_system:
    requires: true
    recommended:
      - event-management
  artifact_kinds:
    - event calendar
    - ticket management
    - attendee check-in
    - schedule
    - financial report
  themes: ["music", "corporate"]
  example_prompt: |
    Generate a Event Management experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: event-management. Accent: #9333EA.
---

# Event Management Skill

> **Tagline:** Every event, perfectly executed.
> **Category:** Events
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Event card
- Attendee row
- Schedule

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #9333EA          /* primary CTAs, active states, max 2/viewport */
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

Vivid Purple `#9333EA` for primary CTAs, event type badges, ticket revenue highlight.

## Typography rules

Inter. Mono for ticket counts, revenue figures, event IDs, and check-in timestamps.

## Layout

Density: **compact**. Calendar view month grid. Event detail: hero + tabbed (overview/attendees/schedule/financials).

## Workflow

1. Load design system `event-management` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: event calendar, ticket management, attendee check-in, schedule.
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

- Show sold % on every event card. Revenue in mono with currency.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never hiding capacity. Rounding ticket revenue.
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
