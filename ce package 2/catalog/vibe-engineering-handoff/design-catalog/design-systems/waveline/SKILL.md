---
name: waveline-skill
description: |
  Product Experience Skill for Waveline. Generates connected product screens
  using the waveline design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "dark theme"
  - "entertainment"
  - "immersive"
  - "music"
  - "streaming"
  - "waveline"
od:
  mode: prototype
  surface: app
  scenario: Streaming
  design_system:
    requires: true
    recommended:
      - waveline
  artifact_kinds:
    - music player
    - artist page
    - album page
    - playlist view
    - search results
  themes: ["default", "teal", "indigo", "warm"]
  example_prompt: |
    Generate a Waveline experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: waveline. Accent: #00BFFF.
---

# Waveline Skill

> **Tagline:** Every beat, your way.
> **Category:** Streaming
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Track row
- Album card
- Player bar
- Waveform
- Artist hero

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #00BFFF          /* primary CTAs, active states, max 2/viewport */
--bg-page / --bg-surface / --bg-sunken / --bg-field
--text-primary / --text-secondary / --text-tertiary
--border / --border-subtle / --border-focus
--shadow-1 / --shadow-2 / --shadow-3
--radius-control: 6px / --radius-card: 10px / --radius-overlay: 16px
--font-mono: 'JetBrains Mono'   /* ALL numbers, IDs, codes, timestamps */
--ok-fg/#16a34a / --warn-fg/#d97706 / --err-fg/#dc2626
```


## Color rules

**Accent — Electric teal `#00C4AA`**
Used on: play/pause button, active track indicator, waveform progress,
active sidebar item, follow button. Maximum 2 uses per visible screen.
On dark backgrounds, teal has natural luminosity — never add glow effects.

**Midnight `#0D0D14`** — page canvas. Deep but not pure black.
**Deep surface `#161621`** — cards, sidebars, panels.
**Elevated surface `#1E1E2D`

## Typography rules

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Artist / album hero | Space Grotesk | 700 | Hero names, album titles |
| Section heading | Space Grotesk | 500 | "New releases", "Your mix" |
| UI body | Inter | 400/500 | Track titles, artist names |
| Metadata | Inter | 400 | Dura

## Layout

Density: **compact**. - Sidebar: 240px fixed, `--bg-page` fill, no border (merges with page).
- Content: fills remaining width, max 1440px, 24px gutters.
- Track row: 48px height, 16px horizontal padding.
- Album card: 180

## Workflow

1. Load design system `waveline` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: music player, artist page, album page, playlist view.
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

- Let album art dominate. Large, unclipped, unfiltered.
- Keep the player bar permanent. Music must never stop because a user navigated.
- Show artist, album, and year together — context gives tracks meaning.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never animate the waveform with CSS transitions — it looks broken at high FPS.
- Never use teal on more than 2 elements simultaneously — it becomes noise.
- Never show a loading spinner for track preview — start instantly or not at all.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Warm, music-passionate. "Now playing." Skip confirmation dialogs for low-stakes actions. CTAs: "Play" not "Begin playback."

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
