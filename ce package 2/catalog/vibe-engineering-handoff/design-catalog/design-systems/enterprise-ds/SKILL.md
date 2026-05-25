---
name: enterprise-ds-skill
description: |
  Product Experience Skill for Enterprise DS. Generates connected product screens
  using the enterprise-ds design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "data dense"
  - "enterprise"
  - "finance"
  - "freight"
  - "healthcare"
  - "multi platform"
od:
  mode: prototype
  surface: app
  scenario: Enterprise
  design_system:
    requires: true
    recommended:
      - enterprise-ds
  artifact_kinds:
    - operations dashboard
    - detail record
    - data table
    - booking form
    - app screen
  themes: ["default", "finance", "healthcare", "violet", "amber", "dark"]
  example_prompt: |
    Generate a Enterprise DS experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: enterprise-ds. Accent: #00337C.
---

# Enterprise DS Skill

> **Tagline:** Operational density first.
> **Category:** Enterprise
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Command-center dashboard
- Detail record
- Filtered list
- Settings / admin
- Builder workspace
- Entertainment home

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #00337C          /* primary CTAs, active states, max 2/viewport */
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

### Brand — violet (default theme)
- **Brand** (`var(--brand)` → `#5c2fcf`, violet.600): primary button fill, active nav pill, focused input outline, selected row tint source
- **Brand hover** (`var(--brand-hover)` → `#4b23b5`, violet.700): hover state on brand-filled elements
- **Brand pressed** (`var(--brand-pressed)` → `#3c1a9a`, violet.800): pressed/active state
- **Brand subtle** (`var(--bran

## Typography rules

### Font families
- **Display / heading**: `var(--font-display)` → `"Manrope", Inter, ui-sans-serif, system-ui, sans-serif`
- **Body / UI / labels**: `var(--font-body)` → `Inter, ui-sans-serif, system-ui, sans-serif`
- **Data / code / IDs**: `var(--font-mono)` → `"JetBrains Mono", ui-monospace, SFMo

## Layout

Density: **compact**. ### Buttons
- **Primary**: `var(--brand)` fill, white text, `var(--btn-h)` 40px height, `var(--btn-radius)` 8px, `var(--btn-px)` 16px horizontal padding. One per view — primary action only.
- **Second

## Workflow

1. Load design system `enterprise-ds` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: operations dashboard, detail record, data table, booking form.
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

- Token contract enforced — only CSS variables from tokens.css, no hardcoded colors.
- Status indicators always use text label + color, never color alone.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use color alone to communicate status — always pair with text label.
- Never override domain-specific color conventions (gain/loss, severity levels, status semantics).
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

### Reflow rules by component class

**Navigation**
- Desktop: side-nav (240px fixed) + topbar (56px)
- Tablet: side-nav collapses to icon-only rail (72px) or hamburger trigger
- Mobile: side-nav beco

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
