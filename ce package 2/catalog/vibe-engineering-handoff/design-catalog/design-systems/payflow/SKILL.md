---
name: payflow-skill
description: |
  Product Experience Skill for PayFlow. Generates connected product screens
  using the payflow design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "api"
  - "commerce"
  - "developer"
  - "fintech"
  - "payflow"
  - "payments"
od:
  mode: prototype
  surface: app
  scenario: Fintech
  design_system:
    requires: true
    recommended:
      - payflow
  artifact_kinds:
    - payment dashboard
    - transaction log
    - dispute management
    - API explorer
    - revenue analytics
  themes: ["default", "dark", "indigo", "teal"]
  example_prompt: |
    Generate a PayFlow experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: payflow. Accent: #6050DC.
---

# PayFlow Skill

> **Tagline:** Money moves. You stay in control.
> **Category:** Fintech
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Payment form
- Transaction row
- API key row
- Revenue chart
- Webhook log
- Dispute card

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #6050DC          /* primary CTAs, active states, max 2/viewport */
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

**Brand — Majorelle Blue `#6050DC`**
Used on primary CTAs, active navigation, chart primary series, and link
text. Maximum 2 visible uses per viewport section. Never decorative.

**Canvas `#F6F8FF`** — the faintest blue tint signals "digital finance"
without being heavy. **Surface `#FFFFFF`** — pure white so figures pop.
**Sunken `#EEF1F8`** — table headers, code blocks, secondary panels.
**Ink `#

## Typography rules

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Headings | Inter | 600/700 | Page titles, section headers |
| Body / UI | Inter | 400/500 | All UI chrome, descriptions |
| All numbers | JetBrains Mono | 500 | Amounts, IDs, API keys, timestamps |
| Code | JetBrains Mono | 400 | Re

## Layout

Density: **compact**. - 6px base unit. Scale: 6/12/18/24/36/48px.
- Dashboard: 4-up metric strip above a full-width data table.
- Sidebar: 220px, white, 1px right border.
- Data table rows: 44px.
- Code panels: `--bg-sunke

## Workflow

1. Load design system `payflow` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: payment dashboard, transaction log, dispute management, API explorer.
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

- Show exact figures always. "£1,234.56", never "£1.2k" on a dashboard.
- Mono for every number in every table column without exception.
- Surface failed payments prominently. Merchants need to know immediately.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never round financial figures for display aesthetics.
- Never use `--brand` on revenue figures — green signals positive, not brand.
- Never show full API keys or webhook secrets without a deliberate reveal action.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Precise. Neutral. No filler. "Payment declined — insufficient funds."
Not "Oops! Something went wrong."
CTAs: "Create payment" not "Get started". "Retry" not "Try again".

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
