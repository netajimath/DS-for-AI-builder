---
name: agent-ops-console-skill
description: |
  Product Experience Skill for Agent OPS Console. Generates connected product screens
  using the agent-ops-console design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "agent"
  - "agents"
  - "ai ops"
  - "automation"
  - "console"
  - "dark theme"
od:
  mode: prototype
  surface: app
  scenario: AI Ops
  design_system:
    requires: true
    recommended:
      - agent-ops-console
  artifact_kinds:
    - agent fleet
    - task queue
    - approvals
    - incident feed
    - deployment
  themes: ["default", "light", "teal", "green"]
  example_prompt: |
    Generate a Agent OPS Console experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: agent-ops-console. Accent: #6D5DF5.
---

# Agent OPS Console Skill

> **Tagline:** Command your AI agents at scale.
> **Category:** AI Ops
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Agent card
- Task queue
- Approvals panel
- Incident feed

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #6D5DF5          /* primary CTAs, active states, max 2/viewport */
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

Slate Violet `#6D5DF5` for primary actions, active agent ring, task progress bars. Dark canvas `#0D0F1A`. Agent active: green tint. Idle: amber tint. Error: red tint — never override.

## Typography rules

Inter for labels. JetBrains Mono for agent IDs, task IDs, execution times, token counts, and error codes.

## Layout

Density: **compact**. Dark system. Agent fleet: 3-up card grid. Task queue: 36px rows. Incident panel: slide-in right.

## Workflow

1. Load design system `agent-ops-console` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: agent fleet, task queue, approvals, incident feed.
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

- Show agent state as text label + colour dot. Latency always in mono on every card.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never hiding error traces. Same visual treatment for active and idle states.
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
