---
name: travel-booking-skill
description: |
  Product Experience Skill for Travel Booking. Generates connected product screens
  using the travel-booking design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "booking"
  - "consumer"
  - "flights"
  - "hotels"
  - "travel"
od:
  mode: prototype
  surface: app
  scenario: Travel
  design_system:
    requires: true
    recommended:
      - travel-booking
  artifact_kinds:
    - flight search
    - hotel browse
    - booking confirmation
    - trip management
    - seat selection
  themes: ["default", "sunset", "ocean", "adventure"]
  example_prompt: |
    Generate a Travel Booking experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: travel-booking. Accent: #0080FF.
---

# Travel Booking Skill

> **Tagline:** The world is waiting. Go find it.
> **Category:** Travel
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Search bar
- Flight card
- Hotel card
- Booking confirmation

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #0080FF          /* primary CTAs, active states, max 2/viewport */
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

Azure Blue `#0080FF` for search CTA and selected flights. Total price always includes taxes.

## Typography rules

Inter. Mono for flight codes, times, durations, prices in tables.

## Layout

Density: **compact**. Search bar pill-style. Flight results full-width. Hotel grid 3-up.

## Workflow

1. Load design system `travel-booking` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: flight search, hotel browse, booking confirmation, trip management.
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

- Show total price including taxes. Flight duration as "11h 25m".
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never amber for sale prices — use brand blue. Hide fees until last step.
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
