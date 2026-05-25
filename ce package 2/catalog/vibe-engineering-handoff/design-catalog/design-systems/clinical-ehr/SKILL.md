---
name: clinical-ehr-skill
description: |
  Product Experience Skill for Clinical EHR. Generates connected product screens
  using the clinical-ehr design system, domain objects, workflow states,
  responsive behaviour, and realistic sample data.
triggers:
  - "clinical"
  - "ehr"
  - "healthcare"
  - "hospital"
  - "medical"
od:
  mode: prototype
  surface: app
  scenario: Healthcare
  design_system:
    requires: true
    recommended:
      - clinical-ehr
  artifact_kinds:
    - patient summary
    - vital signs
    - medications list
    - lab results
    - clinical notes
  themes: ["default", "pediatric", "oncology", "emergency"]
  example_prompt: |
    Generate a Clinical EHR experience with connected screens, realistic domain
    data, responsive behaviour, validation states, and code handoff cues.
    Use design system: clinical-ehr. Accent: #2A6B5F.
---

# Clinical EHR Skill

> **Tagline:** Every patient. Every detail. Every time.
> **Category:** Healthcare
> **Token convention:** vibe-v1 (`--brand`, `--bg-page`, `--text-primary`)

## Domain objects

- Patient header
- Vital sign card
- Medication row
- Lab result row
- SOAP note

## Token contract

The following CSS variables are the ONLY permitted values. No hardcoded colors.

```css
--brand: #2A6B5F          /* primary CTAs, active states, max 2/viewport */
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

**Pine Teal `#2A6B5F`** — active navigation, primary actions.
**Vital status:** normal `--vital-normal` green-tint bg. Abnormal `--vital-abnormal`
amber bg. Critical `--vital-critical` red-tint bg.
**Allergy alerts:** `--allergy-bg` amber-gold, always shown prominently.
**Medication safety:** red for contraindications, amber for interactions.
These medical conventions are never overridden.

## Typography rules

Inter throughout. JetBrains Mono for: patient MRN, NHS/ID numbers, drug
doses and concentrations, lab reference ranges and values, dates/times in
clinical contexts. Lab values: tabular-nums, right-aligned.

## Layout

Density: **compact**. Patient header: sticky 64px with MRN, DOB, allergy alerts, active alerts.
Main content: tabbed (Summary | Vitals | Medications | Labs | Notes | Orders).
Vitals chart: 6-column grid (BP, HR, RR, Temp, 

## Workflow

1. Load design system `clinical-ehr` — paste `:root {}` from `tokens.css` as first `<style>`.
2. Select the appropriate artifact kind from: patient summary, vital signs, medications list, lab results.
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

- Show allergy alerts above the fold on every patient view. Always.
- Show the reference range alongside every lab value — context is safety.
- No hardcoded color values — only CSS variables from token contract above.
- Status always: colour + text label + icon (never colour alone).

## Hard rules

- Never animate critical alerts. Suppress allergy banners on any screen.
- Never use color alone to indicate abnormal values — always show H/L/C flag text.
- Never hardcode colors outside the token contract.
- Never create mobile layouts by squeezing desktop tables — transform to cards.
- Never remove domain-specific workflows (approval steps, severity ratings, SLA timers).

## Voice & copy

Clinical, precise. "BP 148/92 — above reference range" not "Blood pressure high."
Medication: "Metformin 500mg BD PO" — standard clinical abbreviation.

## Handoff format

Return generated screens with:
- Component inventory list
- Token variable usage map
- Sample data structure (JSON)
- Responsive breakpoint notes
- Engineering integration notes (API hooks, data requirements)
