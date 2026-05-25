---
name: news-editorial-skill
description: |
  Product Experience Skill for News Editorial. Generates connected product screens
  using the news-editorial design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "editorial"
  - "journalism"
  - "media"
  - "news"
  - "publishing"
od:
  mode: prototype
  surface: app
  scenario: Media
  design_system:
    requires: true
    recommended:
      - news-editorial
  artifact_kinds:
    - section front
    - article page
    - breaking news
    - newsletter
    - search
  themes: ["default", "dark", "digital", "business"]
  example_prompt: |
    Generate a News Editorial experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: news-editorial. Accent: #960018.
---

# News Editorial Skill

> **Tagline:** The truth, clearly told.
> **Category:** Media
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Breaking ticker
- Section front
- Article
- Newsletter builder

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #960018          /* primary CTAs, active states, max 2/viewport */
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

Carmine `#960018` for breaking ticker, breaking badge, primary CTAs. Opinion: blue. Analysis: green.

## Typography rules

Inter body 15px/1.75. Mono for timestamps, word counts.

## Layout

Density: **compact**. Section front 2/3 + 1/3 grid. Article max 680px centered. Breaking ticker full-width.

## Workflow

1. Load design system `news-editorial` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: section front, article page, breaking news, newsletter.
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

- Left-border red on section headers. Show read time on every article.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never red for non-breaking content. Hiding publication date.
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
