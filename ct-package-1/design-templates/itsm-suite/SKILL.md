---
name: itsm-suite
description: |
  Product experience pack for ITSM. Generates source-backed connected screens,
  domain-specific components, responsive behavior, validation states, and AI-assisted
  workflow patterns for Vibe Code.
triggers:
  - "itsm"
  - "change problem management"
  - "change problem management desktop"
  - "incidents ticket detail"
  - "incidents ticket workspace desktop"
  - "operations reports admin"
  - "operations reports admin desktop"
od:
  mode: prototype
  surface: app
  scenario: itsm
  preview:
    type: html
    entry: example.html
  screens:
    - screens/change-problem-management.html
    - screens/change-problem-management-desktop.html
    - screens/incidents-ticket-detail.html
    - screens/incidents-ticket-workspace-desktop.html
    - screens/operations-reports-admin.html
    - screens/operations-reports-admin-desktop.html
    - screens/self-service-portal.html
    - screens/self-service-portal-desktop.html
    - screens/service-desk-command-center.html
    - screens/service-desk-command-center-desktop.html
  design_system:
    requires: true
    recommended:
      - itsm
  show_widget: true
  example_prompt: |
    Build a ITSM product experience with connected workflows, source-backed
    screens, responsive behavior, realistic data, AI recommendations, validation
    states, and code-ready handoff.
---

# ITSM Skill

## Resource map

```text
itsm-suite/
├── SKILL.md
├── example.html
├── README.md
├── source-map.json
├── screens/
├── previews/
└── data/
```

## Domain objects

- Service desk command center
- Incident ticket queue
- Ticket detail
- Self-service portal
- Change board
- Problem investigation
- SLA timer
- Operations report

## Workflow

1. Detect whether the user asks for the full product suite or one screen.
2. Use `itsm` as the recommended design system.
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
