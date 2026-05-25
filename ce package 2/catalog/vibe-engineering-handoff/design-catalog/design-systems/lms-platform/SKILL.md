---
name: lms-platform-skill
description: |
  Product Experience Skill for LMS Platform. Generates connected product screens
  using the lms-platform design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "certification"
  - "e learning"
  - "education"
  - "enterprise"
  - "lms"
  - "platform"
  - "training"
od:
  mode: prototype
  surface: app
  scenario: Education
  design_system:
    requires: true
    recommended:
      - lms-platform
  artifact_kinds:
    - course catalog
    - lesson player
    - quiz engine
    - learning dashboard
    - certificates
  themes: ["default", "stem", "business", "creative"]
  example_prompt: |
    Generate a LMS Platform experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: lms-platform. Accent: #4169E1.
---

# LMS Platform Skill

> **Tagline:** Learn. Grow. Achieve.
> **Category:** Education
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Course card
- Lesson player
- Quiz question
- Certificate
- Progress dashboard

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #4169E1          /* primary CTAs, active states, max 2/viewport */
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

**Royal Azure `#4169E1`** — course CTAs, active module, progress ring fill, links.
**Complete:** `--complete` green tint. **In progress:** `--in-progress` azure tint.
**Locked:** `--locked` neutral gray — locked content is future, not failure.
Progress bar: brand fill on `--bg-sunken` track.

## Typography rules

Inter for all UI. JetBrains Mono for: lesson IDs, quiz scores (e.g. 84/100),
completion percentages in tables, and certificate IDs.

## Layout

Density: **comfortable**. Course catalog: 3-up grid on desktop. Lesson player: full-width video + 320px
right panel (chapters/notes). Quiz: single-question centered, max 640px.
Progress dashboard: 2-up card grid.

## Workflow

1. Load design system `lms-platform` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: course catalog, lesson player, quiz engine, learning dashboard.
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

- Show progress everywhere — learners are motivated by advancement.
- Certificate preview as soon as course completed. Streak counters are motivating.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use red for locked content — it's aspirational, not forbidden.
- Never hide progress on dashboard — every % completed matters to the learner.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Encouraging. "You're 72% through this course — keep going!"
Achievement: "Congratulations! You've earned your certificate."
Quiz: "Almost! Review section 3 and try again."

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
