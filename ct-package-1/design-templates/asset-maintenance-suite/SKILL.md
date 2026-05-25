---
name: asset-maintenance-suite
description: |
  Product experience pack for Asset Maintenance. Generates source-backed connected screens,
  domain-specific components, responsive behavior, validation states, and AI-assisted
  workflow patterns for Vibe Code.
triggers:
  - "asset-maintenance"
  - "asset maintenance"
  - "asset detail telemetry"
  - "asset registry detail desktop"
  - "field inspection checklists"
  - "inspections defect triage desktop"
  - "maintenance command center"
  - "maintenance command center desktop"
od:
  mode: prototype
  surface: app
  scenario: asset-maintenance
  preview:
    type: html
    entry: example.html
  screens:
    - screens/asset-detail-telemetry.html
    - screens/asset-registry-detail-desktop.html
    - screens/field-inspection-checklists.html
    - screens/inspections-defect-triage-desktop.html
    - screens/maintenance-command-center.html
    - screens/maintenance-command-center-desktop.html
    - screens/predictive-analytics-reports.html
    - screens/reliability-reporting-desktop.html
    - screens/work-order-lifecycle.html
    - screens/work-orders-scheduling-desktop.html
  design_system:
    requires: true
    recommended:
      - asset-maintenance
  show_widget: true
  example_prompt: |
    Build a Asset Maintenance product experience with connected workflows, source-backed
    screens, responsive behavior, realistic data, AI recommendations, validation
    states, and code-ready handoff.
---

# Asset Maintenance Skill

## Resource map

```text
asset-maintenance-suite/
├── SKILL.md
├── example.html
├── README.md
├── source-map.json
├── screens/
├── previews/
└── data/
```

## Domain objects

- Asset registry detail
- Telemetry card
- Inspection checklist
- Defect triage
- Work order scheduler
- Reliability report
- Predictive analytics
- Maintenance timeline

## Workflow

1. Detect whether the user asks for the full product suite or one screen.
2. Use `asset-maintenance` as the recommended design system.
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
