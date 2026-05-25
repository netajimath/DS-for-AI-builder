---
name: codevault-skill
description: |
  Product Experience Skill for CodeVault. Generates connected product screens
  using the codevault design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "code"
  - "codevault"
  - "collaboration"
  - "developer"
  - "devops"
  - "git"
od:
  mode: prototype
  surface: app
  scenario: Developer tools
  design_system:
    requires: true
    recommended:
      - codevault
  artifact_kinds:
    - repository browser
    - pull request review
    - code diff
    - commit history
    - CI pipeline
  themes: ["default", "dark", "purple", "green"]
  example_prompt: |
    Generate a CodeVault experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: codevault. Accent: #0969DA.
---

# CodeVault Skill

> **Tagline:** Every line has a story.
> **Category:** Developer tools
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Repo card
- PR review card
- Diff hunk
- Commit row
- CI status check
- Branch pill

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #0969DA          /* primary CTAs, active states, max 2/viewport */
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

**Brand `#0969DA`** — used on primary CTAs, PR review button, branch
name links, and active tab underlines. Max 2 uses per viewport section.

**Slate canvas `#F6F8FA`** — the standard GitHub-family slate.
**Surface `#FFFFFF`** — code files, PR descriptions, issue bodies.
**Dark `#0D1117`** — dark mode base; also used for code block backgrounds.

**Diff colors (never change):**
- Added lines: `--di

## Typography rules

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| UI labels | Inter | 400/500 | All navigation, descriptions |
| Code | JetBrains Mono | 400 | All source code, diffs, terminals |
| Line numbers | JetBrains Mono | 400 | Diff gutter, always `--text-tertiary` |
| Commit hashes | JetBr

## Layout

Density: **compact**. - Sidebar: 240px, repo file tree.
- PR diff: full-width, 2-column (old | new) at desktop, unified at mobile.
- Commit row: 44px. File row: 36px.
- Code line height: 1.45 (tighter than prose for scanni

## Workflow

1. Load design system `codevault` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: repository browser, pull request review, code diff, commit history.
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

- Right-align line numbers in diffs. Left-align code. Never break this.
- Always show the branch name in mono, prefixed with a branch icon.
- Show relative time ("3 hours ago") alongside absolute on hover tooltip.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use decorative colors on code syntax highlighting — system syntax themes handle that.
- Never round commit hashes — 7 chars exactly, always mono.
- Never show the full 40-char SHA anywhere in the UI.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

- Diff colors (green/red) must also have `+` / `-` markers for color-blind users.
- PR status must include text, not just a colored dot.
- Code blocks must be keyboard-scrollable.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
