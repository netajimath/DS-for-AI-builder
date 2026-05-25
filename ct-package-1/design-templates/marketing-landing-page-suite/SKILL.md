---
name: marketing-landing-page-suite
description: |
  Product experience pack for Marketing Landing Page. Landing page creation, content editing, lead routing, publishing governance, and analytics optimization.
triggers:
  - "marketing-landing-page"
  - "marketing landing page"
  - "marketing-conversion"
  - "landing page preview desktop light"
  - "publishing governance desktop light"
  - "landing page preview visitor experience light"
  - "content editor desktop light"
  - "analytics optimization desktop light"
  - "lead capture crm routing desktop light"
od:
  mode: prototype
  surface: app
  scenario: marketing-conversion
  preview:
    type: html
    entry: example.html
  screens:
    - screens/landing-page-preview-desktop-light.html
    - screens/publishing-governance-desktop-light.html
    - screens/landing-page-preview-visitor-experience-light.html
    - screens/content-editor-desktop-light.html
    - screens/analytics-optimization-desktop-light.html
    - screens/lead-capture-crm-routing-desktop-light.html
    - screens/landing-page-preview-desktop.html
    - screens/content-editor-section-builder-light.html
    - screens/lead-capture-crm-routing-light.html
    - screens/publishing-governance-admin-light.html
    - screens/analytics-experiments-optimization-light.html
    - screens/content-editor-desktop.html
    - screens/publishing-governance-desktop.html
    - screens/lead-capture-crm-routing-desktop.html
    - screens/analytics-optimization-desktop.html
    - screens/analytics-experiments-optimization.html
    - screens/publishing-governance-admin.html
    - screens/lead-capture-crm-routing.html
    - screens/landing-page-preview-visitor-experience.html
    - screens/content-editor-section-builder.html
  design_system:
    requires: true
    recommended:
      - marketing-landing-page
  show_widget: true
  example_prompt: |
    Generate a Marketing Landing Page experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Marketing Landing Page Skill

This is a multi-screen Product Experience Pack. It should generate a connected product experience, not a single generic dashboard.

## Resource map

```text
marketing-landing-page-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/
```

## Domain objects

Use domain-specific records from the uploaded screens and `sample-marketing-landing-page-data.json`. Avoid generic records like Item 1, User 1, or Revenue Chart unless the uploaded product actually uses them.

## Workflow

1. Detect the product intent and select `marketing-landing-page` as the design system.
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
