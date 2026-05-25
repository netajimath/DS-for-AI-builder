---
name: performance-review-suite
description: |
  Product experience pack for Performance Review. Performance review and growth calibration system for self-assessment, manager feedback, goals, development plans, and HR calibration.
triggers:
  - "performance-review"
  - "performance review"
  - "hr"
  - "self assessment evidence builder desktop"
  - "review dashboard cycle overview desktop"
  - "manager feedback ratings desktop"
  - "goals development plan feedback desktop"
  - "hr calibration reports admin desktop"
  - "hr calibration reports admin"
od:
  mode: prototype
  surface: app
  scenario: hr
  preview:
    type: html
    entry: example.html
  screens:
    - screens/self-assessment-evidence-builder-desktop.html
    - screens/review-dashboard-cycle-overview-desktop.html
    - screens/manager-feedback-ratings-desktop.html
    - screens/goals-development-plan-feedback-desktop.html
    - screens/hr-calibration-reports-admin-desktop.html
    - screens/hr-calibration-reports-admin.html
    - screens/goals-development-plan-feedback.html
    - screens/manager-feedback-ratings.html
    - screens/self-assessment-evidence-builder.html
    - screens/review-dashboard-cycle-overview.html
  design_system:
    requires: true
    recommended:
      - performance-review
  show_widget: true
  example_prompt: |
    Generate a Performance Review experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Performance Review Skill

This is a multi-screen Product Experience Pack. It should generate a connected product experience, not a single generic dashboard.

## Resource map

```text
performance-review-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/
```

## Domain objects

Use domain-specific records from the uploaded screens and `sample-performance-review-data.json`. Avoid generic records like Item 1, User 1, or Revenue Chart unless the uploaded product actually uses them.

## Workflow

1. Detect the product intent and select `performance-review` as the design system.
2. Choose the relevant screen or full suite.
3. Preserve the uploaded screen hierarchy and domain-specific objects.
4. Apply the flexible token color system.
5. Generate desktop/tablet/mobile behavior based on the screen names and layout.
6. Add AI recommendations only where they support a real decision.
7. Validate accessibility, responsive behavior, and domain fit.
8. Hand off React/HTML/CSS-ready structure with file map.

## Required output

- Shared shell/navigation
- Product-specific KPIs, records, panels, and workflows
- Realistic data
- Responsive states
- Loading, empty, error, success, permission-restricted states
- AI insight / recommendation card where appropriate
- Code handoff cues

## Responsive rules

- Desktop: preserve full workspace with navigation, tables, and detail panels.
- Tablet: use priority columns and side drawers.
- Mobile: convert dense tables to cards and use sticky primary actions.

## Validation rules

- No generic repeated layout.
- Each screen must have a distinct purpose.
- Tables must have mobile alternatives.
- Color changes must happen through tokens.
- Critical actions must include confirmation and audit data where needed.

## Handoff format

Return the selected screen list, component map, token dependencies, validation report, and export-ready file paths.

## Hard rules

- Do not overwrite product-specific screen identity.
- Do not remove uploaded preview/screens.
- Do not create one generic shell for all screens.
- Do not use raw colors outside token files.
