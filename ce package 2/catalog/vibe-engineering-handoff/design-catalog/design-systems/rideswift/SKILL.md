---
name: rideswift-skill
description: |
  Product Experience Skill for RideSwift. Generates connected product screens
  using the rideswift design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "consumer"
  - "geo"
  - "maps"
  - "mobility"
  - "rideswift"
  - "transport"
od:
  mode: prototype
  surface: app
  scenario: Mobility
  design_system:
    requires: true
    recommended:
      - rideswift
  artifact_kinds:
    - ride request screen
    - driver matched
    - trip in progress
    - fare receipt
    - ride history
  themes: ["default", "light", "night", "business"]
  example_prompt: |
    Generate a RideSwift experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: rideswift. Accent: #1CA9C9.
---

# RideSwift Skill

> **Tagline:** Your ride in seconds.
> **Category:** Mobility
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Request bar
- Car selector
- Driver card
- Fare breakdown
- Surge indicator
- Trip status bar

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #1CA9C9          /* primary CTAs, active states, max 2/viewport */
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

**Brand — Pacific Cyan `#1CA9C9`**
Used on: primary CTA ("Request RideSwift"), active driver marker,
ETA countdown ring, selected car type highlight. Max 2 uses per screen.
On the black background, cyan has natural brightness — never add glow.

**Black canvas `#000000`** — pure black. Not dark gray. Not navy. Black.
**Surface `#1A1A1A`** — cards, bottom sheets, map overlays.
**Sunken `#262626`** —

## Typography rules

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| ETA number | Inter | 700 | Large ETA countdown |
| Driver name | Inter | 600 | Primary card title |
| Body / labels | Inter | 400/500 | All UI chrome |
| Fare amounts | Inter | 600 + tabular-nums | All prices |
| License plate | Int

## Layout

Density: **compact**. - Mobile-primary: 390px viewport base.
- Bottom sheet: slides from bottom, 80px handle, fills 55–90% of screen.
- Map fills full viewport. UI overlays at top (search bar) and bottom (sheet).
- Driver 

## Workflow

1. Load design system `rideswift` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: ride request screen, driver matched, trip in progress, fare receipt.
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

- Keep the map visible at all times — never full-screen UI blocking the map.
- Show ETA as the largest number on any active trip screen.
- Amber surge indicator: clear, calm, never alarming. "1.4× surge pricing.".
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use red for surge — it creates anxiety. Use amber.
- Never show fare breakdowns during the request flow — only after trip end.
- Never animate the ETA counter — it should feel live, not computed.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

- Black on cyan (`#000` on `#1CA9C9`) = 6.1:1 ✓
- ETA number needs `aria-live="polite"` for screen reader updates.
- Bottom sheet needs focus trap when open.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
