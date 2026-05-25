---
name: threadline-skill
description: |
  Product Experience Skill for ThreadLine. Generates connected product screens
  using the threadline design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "async"
  - "channels"
  - "communication"
  - "messaging"
  - "team"
  - "threadline"
od:
  mode: prototype
  surface: app
  scenario: Communication
  design_system:
    requires: true
    recommended:
      - threadline
  artifact_kinds:
    - channel view
    - direct message
    - thread
    - search results
    - user profile
  themes: ["default", "aubergine-dark", "ocean", "slate"]
  example_prompt: |
    Generate a ThreadLine experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: threadline. Accent: #1D9E75.
---

# ThreadLine Skill

> **Tagline:** Less noise. More signal.
> **Category:** Communication
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Channel item
- Message row
- Thread reply
- Emoji reaction
- Mention
- Huddle bar

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #1D9E75          /* primary CTAs, active states, max 2/viewport */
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

**Sidebar — Deep Aubergine `#1A0034`**
The structural shell. White text at 72% opacity for inactive items,
100% for active. Hover: 8% white overlay. Active: 14% white overlay.

**Brand accent — Teal `#1D9E75`**
Active channel indicator (left bar), typing cursor, your own avatar ring,
read-receipt ticks, online status dot. Max 2 visible uses per panel.

**Mention highlight — `--mention-bg` `#FFF8E6

## Typography rules

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Channel name (sidebar) | Inter | 400 | Inactive channel |
| Channel name (active) | Inter | 700 | Bold when active or unread |
| Message sender | Inter | 700 | Always bold |
| Message body | Inter | 400 | 15px / 1.5 line-height |
| 

## Layout

Density: **compact**. - Sidebar: 260px, `--bg-sidebar`.
- Message thread: fill remaining width.
- Message row: 8px top padding, avatar 36px, 12px gap.
- Code blocks: `--bg-sunken`, mono 13px, 12px padding.
- Composer: fixe

## Workflow

1. Load design system `threadline` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: channel view, direct message, thread, search results.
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

- Bold unread channel names — this is the core navigation signal.
- Amber for @mentions — warm, important, not alarming.
- Show timestamp on message hover, not permanently.
- Thread replies stay collapsed until clicked.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use red for mentions or notifications (that's error state).
- Never show notification badges on every channel — only unread ones.
- Never animate incoming messages — sudden movement disrupts reading.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

- Sidebar color contrast: white text on `#1A0034` = 12.8:1 ✓
- Reaction pills must be keyboard-operable.
- @mention highlights must not rely on color alone — include bold styling.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
