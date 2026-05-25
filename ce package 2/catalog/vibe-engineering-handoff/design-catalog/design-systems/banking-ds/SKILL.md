---
name: banking-ds-skill
description: |
  Product Experience Skill for Banking DS. Generates connected product screens
  using the banking-ds design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "accounts"
  - "banking"
  - "enterprise"
  - "finance"
  - "payments"
od:
  mode: prototype
  surface: app
  scenario: Banking
  design_system:
    requires: true
    recommended:
      - banking-ds
  artifact_kinds:
    - account dashboard
    - transaction history
    - fund transfer
    - card management
    - loan overview
  themes: ["default", "corporate", "digital", "wealth"]
  example_prompt: |
    Generate a Banking DS experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: banking-ds. Accent: #002147.
---

# Banking DS Skill

> **Tagline:** Trusted by millions. Built for billions.
> **Category:** Banking
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Account card
- Transaction row
- Transfer form
- Card tile
- Loan summary

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #002147          /* primary CTAs, active states, max 2/viewport */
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

**Oxford Navy `#002147`** — header strip, primary CTAs, active nav.
Credit/incoming: `--credit` green. Debit/outgoing: `--debit` red.
Pending: `--warn-*` amber on `#FFF7ED` background.
Never use brand navy on financial figures — amounts use semantic colors.

## Typography rules

Inter for all UI. JetBrains Mono mandatory for: account numbers, sort codes,
IBANs, card numbers, transaction IDs, all amounts. Amounts: tabular-nums,
right-aligned, always 2 decimal places. Never round for display.

## Layout

Density: **compact**. Compact density. Account strip: full-width navy header, white text.
Transaction table: 44px rows. Sidebar: 220px, account selector.
Card panel: 2-up grid on desktop.

## Workflow

1. Load design system `banking-ds` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: account dashboard, transaction history, fund transfer, card management.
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

- Show exact balances — never round. Transaction reference always mono.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use navy on amounts. Never show "approximately" with money.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Neutral, exact. "Direct Debit — British Gas — £84.50" not "Energy payment."
Error: "Insufficient funds. Available balance: £12.40."

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
