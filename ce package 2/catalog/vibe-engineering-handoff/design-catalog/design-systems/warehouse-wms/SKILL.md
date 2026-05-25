---
name: warehouse-wms-skill
description: |
  Product Experience Skill for Warehouse WMS. Generates connected product screens
  using the warehouse-wms design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "inventory"
  - "operations"
  - "supply chain"
  - "warehouse"
  - "wms"
od:
  mode: prototype
  surface: app
  scenario: Supply Chain
  design_system:
    requires: true
    recommended:
      - warehouse-wms
  artifact_kinds:
    - inventory dashboard
    - pick list
    - receiving dock
    - bin management
    - cycle count
  themes: ["default", "cold-chain", "hazmat", "returns"]
  example_prompt: |
    Generate a Warehouse WMS experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: warehouse-wms. Accent: #4C9085.
---

# Warehouse WMS Skill

> **Tagline:** Right item. Right place. Right time.
> **Category:** Supply Chain
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Inventory row
- Pick task
- Receiving dock
- Bin location card
- Cycle count

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #4C9085          /* primary CTAs, active states, max 2/viewport */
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

**Verdigris `#4C9085`** — primary actions, active nav, confirmed items.
**Stock status:** `--stock-ok` green when ≥50% of reorder point. `--stock-warn`
amber when 10-49%. `--stock-low` red when <10% or zero.
**Pick confirmation:** `--pick-bg` blue-tint when item is being picked.

## Typography rules

Inter for labels. JetBrains Mono for: SKUs, bin locations (e.g. A-04-B-02),
lot numbers, serial numbers, quantities, weights, and barcode values.

## Layout

Density: **compact**. Desktop: compact 36px rows. Mobile/tablet: 56px touch targets.
Receiving dock: large scan-friendly interface. Pick list: step-by-step.

## Workflow

1. Load design system `warehouse-wms` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: inventory dashboard, pick list, receiving dock, bin management.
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

- Show bin location in large mono — staff are scanning and walking.
- Color-code stock levels prominently on inventory screens.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never small touch targets for confirm/reject on mobile — warehouse gloves.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

All stock status indicators: color + text + icon.
Scan confirmation: visual AND audible feedback.
Large minimum touch targets: 56px on all operational screens.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
