---
name: enterprise-saas-skill
description: |
  Product Experience Skill for Enterprise SaaS. Generates connected product screens
  using the enterprise-saas design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "enterprise"
  - "platform"
  - "saas"
  - "users"
od:
  mode: prototype
  surface: app
  scenario: SaaS
  design_system:
    requires: true
    recommended:
      - enterprise-saas
  artifact_kinds:
    - usage dashboard
    - user management
    - billing
    - feature flags
    - API analytics
  themes: ["startup", "dark"]
  example_prompt: |
    Generate a Enterprise SaaS experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: enterprise-saas. Accent: #4169E1.
---

# Enterprise SaaS Skill

> **Tagline:** Built for scale. Designed for teams.
> **Category:** SaaS
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Usage card
- User row
- Billing row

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

Royal Azure `#4169E1` for primary CTAs, active plan badge, usage bars.

## Typography rules

Inter. Mono for MRR figures, user counts, API usage, and account IDs.

## Layout

Density: **compact**. Compact. Usage dashboard: 4-up KPIs. User management: sortable table. Billing: invoice list.

## Workflow

1. Load design system `enterprise-saas` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: usage dashboard, user management, billing, feature flags.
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

- Show usage % against plan limit always. MRR trend prominent on admin dashboard.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never hiding plan limits. Rounding MRR figures.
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
