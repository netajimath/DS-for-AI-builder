---
name: itam-suite
description: |
  Product experience pack for IT Asset Management. Generates source-backed connected screens,
  domain-specific components, responsive behavior, validation states, and AI-assisted
  workflow patterns for Vibe Code.
triggers:
  - "itam"
  - "it asset management"
  - "it-asset-management"
  - "asset command center"
  - "asset command center desktop"
  - "hardware inventory"
  - "hardware inventory desktop"
  - "lifecycle procurement"
  - "lifecycle procurement desktop"
od:
  mode: prototype
  surface: app
  scenario: itam
  preview:
    type: html
    entry: example.html
  screens:
    - screens/asset-command-center.html
    - screens/asset-command-center-desktop.html
    - screens/hardware-inventory.html
    - screens/hardware-inventory-desktop.html
    - screens/lifecycle-procurement.html
    - screens/lifecycle-procurement-desktop.html
    - screens/reports-finance.html
    - screens/reports-finance-desktop.html
    - screens/software-licenses.html
    - screens/software-licenses-desktop.html
  design_system:
    requires: true
    recommended:
      - itam
  show_widget: true
  example_prompt: |
    Build a IT Asset Management product experience with connected workflows, source-backed
    screens, responsive behavior, realistic data, AI recommendations, validation
    states, and code-ready handoff.
---

# IT Asset Management Skill

## Resource map

```text
itam-suite/
├── SKILL.md
├── example.html
├── README.md
├── source-map.json
├── screens/
├── previews/
└── data/
```

## Domain objects

- Asset command center
- Hardware inventory
- Software license view
- Lifecycle procurement
- Finance report
- Compliance status
- Owner allocation
- Refresh history

## Workflow

1. Detect whether the user asks for the full product suite or one screen.
2. Use `itam` as the recommended design system.
3. Generate connected navigation and shared data context across screens.
4. Preserve the source-backed screen intent from `screens/`.
5. Use domain-specific KPIs, tables, cards, timelines, forms, and approval states.
6. Add AI assistance only where it improves the workflow, with confidence and rationale.

## Required output

- Shared shell/navigation
- Screen-specific layout, not a generic repeated dashboard
- Loading, empty, error, permission-restricted, and success states
- Responsive desktop/tablet/mobile behavior
- Accessible labels and focus-visible states
- Token-driven color and spacing
- show_widget-compatible summary

## Responsive rules

- Desktop: full workspace with navigation, data tables, panels, and action zones.
- Tablet: reduce columns, preserve priority actions, use slide-over detail panels.
- Mobile: convert records/tables into cards, use sticky actions, and avoid hover-only controls.

## Validation rules

- No generic placeholder metrics.
- No hardcoded colors outside local tokens.
- Every generated page must match the domain object vocabulary.
- AI actions require confidence, rationale, and user approval when action is risky.
- Tables must transform into mobile cards.

## Handoff format

Return generated routes, screens, components, mock data, tokens used, validation summary, and code/export notes.

## Hard rules

- Do not reuse a generic hero + cards + table shell for every screen.
- Do not mix this product's vocabulary with unrelated domains.
- Do not hide destructive or high-impact actions without confirmation.
- Do not omit audit/history where the source screen implies governance or operational accountability.
