---
name: stayhaven-skill
description: |
  Product Experience Skill for StayHaven. Generates connected product screens
  using the stayhaven design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "editorial"
  - "hospitality"
  - "marketplace"
  - "property"
  - "stayhaven"
  - "travel"
  - "warm"
od:
  mode: prototype
  surface: app
  scenario: Marketplace
  design_system:
    requires: true
    recommended:
      - stayhaven
  artifact_kinds:
    - property listing page
    - search results
    - booking flow
    - host dashboard
    - confirmation screen
  themes: ["default", "coastal", "forest", "dark"]
  example_prompt: |
    Generate a StayHaven experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: stayhaven. Accent: #CC5500.
---

# StayHaven Skill

> **Tagline:** Find your perfect stay, anywhere.
> **Category:** Marketplace
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Listing card
- Availability calendar
- Price breakdown
- Host profile
- Review card

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #CC5500          /* primary CTAs, active states, max 2/viewport */
--bg-page / --bg-surface / --bg-sunken / --bg-field
--text-primary / --text-secondary / --text-tertiary
--border / --border-subtle / --border-focus
--shadow-1 / --shadow-2 / --shadow-3
--radius-control: 6px / --radius-card: 10px / --radius-overlay: 16px
--font-mono: 'JetBrains Mono'   /* ALL numbers, IDs, codes, timestamps */
--ok-fg/#16a34a / --warn-fg/#d97706 / --err-fg/#dc2626
```


## Color rules

**Accent — Terracotta `#C4633A`**  
A warm, earthy burnt orange. One visible use per screen: the primary CTA, the
save/heart button in its active state, or a single editorial accent stripe.
Never used as a background fill larger than a badge. Never in gradients.

**Canvas — Parchment `#FDFAF6`**  
The page background. Warmer than white, never cream or beige-heavy. Gives
photographs room to breathe

## Typography rules

| Role | Family | Weight | Size |
|------|--------|--------|------|
| Display / hero | Playfair Display | 700 | 48–72px |
| Heading L/M | Playfair Display | 600 | 28–40px |
| Heading S / title | Inter | 600 | 18–24px |
| Body / UI | Inter | 400/500 | 14–16px |
| Data / price / ID | Inter | 600 | 13–

## Layout

Density: **comfortable**. - 4px base unit. Scale: 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96px.
- Listing grid: `repeat(auto-fill, minmax(280px, 1fr))`, 16px gap desktop,
  8px gap mobile.
- Map / list split: 55 / 45 at 1200px+;

## Workflow

1. Load design system `stayhaven` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: property listing page, search results, booking flow, host dashboard.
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

- Let listing photography dominate every screen. UI supports, never competes.
- Show host personality — name, photo, response rate — before amenities.
- Surface the total price (with fees) as early as possible. No surprise reveals.
- Use warm, inviting copy: "Your home for the weekend" not "Property ID 48291".
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use `--brand` as a fill on large surface areas — it overwhelms the warmth.
- Never stack more than 2 CTAs at the same visual level.
- Never show ratings without the review count — "5.0" means nothing alone.
- Never use cold grays. Every neutral must have a warm undertone.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Short. Warm. Human. Write as if a trusted friend is recommending the place.
- Property descriptions: active voice, sensory detail, 2–3 sentences max.
- CTAs: "Book your stay" not "Submit". "Save" not 

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
