---
name: contract-review-workbench-skill
description: |
  Product Experience Skill for Contract Review Workbench. Generates connected product screens
  using the contract-review-workbench design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "compliance"
  - "contract"
  - "contracts"
  - "legal"
  - "review"
  - "workbench"
od:
  mode: prototype
  surface: app
  scenario: Legal
  design_system:
    requires: true
    recommended:
      - contract-review-workbench
  artifact_kinds:
    - contract queue
    - clause analysis
    - annotation
    - signature workflow
    - contract archive
  themes: ["default", "legal", "corporate", "risk"]
  example_prompt: |
    Generate a Contract Review Workbench experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: contract-review-workbench. Accent: #1A3E2F.
---

# Contract Review Workbench Skill

> **Tagline:** Review smarter. Sign with confidence.
> **Category:** Legal
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Contract card
- Clause row
- Annotation sidebar
- Signature tracker

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #1A3E2F          /* primary CTAs, active states, max 2/viewport */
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

Forest Navy `#1A3E2F` for annotations, approval markers, primary CTAs. Risky clauses: amber background. Approved: green. Signature pending: blue tint.

## Typography rules

Inter for UI. Serif (Georgia/Lora) for document body text. Mono for contract IDs, clause numbers, dates, party identifiers.

## Layout

Density: **compact**. Two-panel: document viewer (60%) + clause analysis (40%). Signature workflow: step-by-step centered.

## Workflow

1. Load design system `contract-review-workbench` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: contract queue, clause analysis, annotation, signature workflow.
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

- Flag risky clauses with amber background. Show clause number in mono always.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never removing clause numbers — they are legal references. Auto-approving without human review.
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
