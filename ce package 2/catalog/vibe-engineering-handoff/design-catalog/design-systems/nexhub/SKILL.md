---
name: nexhub-skill
description: |
  Product Experience Skill for NexHub. Generates connected product screens
  using the nexhub design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "collaboration"
  - "database"
  - "nexhub"
  - "notes"
  - "productivity"
  - "workspace"
od:
  mode: prototype
  surface: app
  scenario: Productivity
  design_system:
    requires: true
    recommended:
      - nexhub
  artifact_kinds:
    - document editor
    - database view
    - project board
    - team wiki
    - personal notes
  themes: ["default", "dark-mode", "forest", "amber"]
  example_prompt: |
    Generate a NexHub experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: nexhub. Accent: #2A9FBF.
---

# NexHub Skill

> **Tagline:** Think together. Build anything.
> **Category:** Productivity
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Page sidebar
- Block types
- Inline command palette
- Database views
- Page header

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #2A9FBF          /* primary CTAs, active states, max 2/viewport */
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

**Brand — Cerulean `#2A9FBF`**
Used on: cursor/caret, active page in sidebar, selected block outline,
hover link underline, inline command palette highlight. Max 2 uses per view.

**Canvas `#FAFAF8`** — warm off-white. Not pure white — slightly warm to
reduce eye strain during long writing sessions.
**Surface `#FFFFFF`** — page editor background. Pure white so the text
looks like a real document.


## Typography rules

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Page title | Lora (serif) | 600 | H1 page headings only |
| Section heading | Lora | 400 | H2/H3 in document body |
| UI / navigation | Inter | 400/500 | All sidebar, toolbar, metadata |
| Inline code | JetBrains Mono | 400 | Code s

## Layout

Density: **comfortable**. - Sidebar: 240px, `--bg-sunken`, no border.
- Editor: max 680px centered, 48px side padding on desktop.
- Block padding: 3px top/bottom for comfortable density.
- Database row: 34px.

## Workflow

1. Load design system `nexhub` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: document editor, database view, project board, team wiki.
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

- Keep the editor at max 680px. Wide text is hard to read; NexHub respects that.
- Show page icons (emoji) alongside every page title — they aid quick visual scanning.
- In database tables, right-align numbers, left-align text — standard table convention.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use Lora in the sidebar — it clashes with the workspace UI feel.
- Never animate individual block renders — it interrupts writing flow.
- Never show toolbar buttons unless the user has selected text or hovered a block.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Minimal, functional, occasionally warm. "Untitled" as default page title —
never "New Document 1". Empty state: "Press / to add content."

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
