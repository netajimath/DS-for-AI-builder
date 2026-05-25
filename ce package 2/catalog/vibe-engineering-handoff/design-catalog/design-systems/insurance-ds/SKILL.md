---
name: insurance-ds-skill
description: |
  Product Experience Skill for Insurance DS. Generates connected product screens
  using the insurance-ds design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "claims"
  - "enterprise"
  - "insurance"
  - "policy"
  - "underwriting"
od:
  mode: prototype
  surface: app
  scenario: Insurance
  design_system:
    requires: true
    recommended:
      - insurance-ds
  artifact_kinds:
    - policy dashboard
    - claim filing
    - claim tracker
    - quote calculator
    - renewal flow
  themes: ["default", "health", "life", "corporate"]
  example_prompt: |
    Generate a Insurance DS experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: insurance-ds. Accent: #0072BB.
---

# Insurance DS Skill

> **Tagline:** Protected today. Ready for tomorrow.
> **Category:** Insurance
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Policy card
- Claim card
- Coverage comparison
- Quote calculator
- Document row

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #0072BB          /* primary CTAs, active states, max 2/viewport */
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

**French Blue `#0072BB`** — primary CTAs, policy header, active nav.
Claim open: warm amber `--claim-open` background. Claim closed: `--claim-closed`.
Premium highlight: `--premium-highlight` pale blue. Never red for open claims
— red signals error; open claims are normal workflow.

## Typography rules

Inter throughout. JetBrains Mono for: policy numbers, claim IDs, amounts,
dates in tables, and reference codes. Coverage amounts: tabular-nums,
always showing currency symbol.

## Layout

Density: **compact**. Policy cards: 2-up desktop grid. Claims table: 44px rows.
Document list: compact, 36px rows. Sidebar: 220px policy navigator.

## Workflow

1. Load design system `insurance-ds` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: policy dashboard, claim filing, claim tracker, quote calculator.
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

- Show policy numbers prominently in mono — policyholders need them.
- for calls and correspondence. Always show renewal date.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never use red for open/active claims — they're not errors. Use amber.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Clear, reassuring, specific. "Your claim is being reviewed. Expected
decision: 3 working days." Not "We're working on it!"
Policy: "Buildings insurance — £750,000 cover" not "Home policy type A."

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
