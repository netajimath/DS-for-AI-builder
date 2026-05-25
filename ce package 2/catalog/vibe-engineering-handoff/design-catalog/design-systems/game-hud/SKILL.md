---
name: game-hud-skill
description: |
  Product Experience Skill for Game HUD. Generates connected product screens
  using the game-hud design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "consumer"
  - "dark theme"
  - "entertainment"
  - "esports"
  - "game"
  - "gaming"
od:
  mode: prototype
  surface: app
  scenario: Gaming
  design_system:
    requires: true
    recommended:
      - game-hud
  artifact_kinds:
    - in-game HUD
    - game lobby
    - leaderboard
    - achievement center
    - item store
  themes: ["default", "cyberpunk", "blood", "stealth"]
  example_prompt: |
    Generate a Game HUD experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: game-hud. Accent: #6F00FF.
---

# Game HUD Skill

> **Tagline:** Victory favours the prepared.
> **Category:** Gaming
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- HUD overlay
- Leaderboard
- Achievement card
- Item store

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #6F00FF          /* primary CTAs, active states, max 2/viewport */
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

Electric Indigo `#6F00FF` for HUD panels. Gain green, loss red, gold for top rank.

## Typography rules

Inter labels. Mono for kills, scores, cooldowns, ping, coordinates, timers.

## Layout

Density: **compact**. Dark system. Semi-transparent HUD panels. Ability slots 50px. Minimap circular.

## Workflow

1. Load design system `game-hud` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: in-game HUD, game lobby, leaderboard, achievement center.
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

- Low opacity HUD so game world shows through. Precise cooldown timers.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never solid opaque HUD backgrounds. Animating cooldown timer text.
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
