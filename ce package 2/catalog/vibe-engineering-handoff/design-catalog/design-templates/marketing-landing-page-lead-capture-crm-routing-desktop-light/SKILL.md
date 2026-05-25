---
name: marketing-landing-page-lead-capture-crm-routing-desktop-light
description: |
  Standalone screen template for Conversion Studio | Lead Management Workbench within the Marketing Landing Page product experience.
triggers:
  - "lead capture crm routing desktop light"
  - "marketing landing page"
  - "marketing-conversion"
od:
  mode: prototype
  surface: page
  scenario: marketing-conversion
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - marketing-landing-page
  show_widget: true
---

# Conversion Studio | Lead Management Workbench

Use this standalone template when the user asks for this specific screen rather than the full Marketing Landing Page suite.

## Workflow

Generate this page with the source-backed layout, tokenized styles, responsive behavior, domain-specific data, and validation states.

## Responsive rules

Desktop preserves the source layout; mobile converts dense tables/panels into cards.

## Validation rules

Use registered tokens, preserve domain objects, and avoid generic placeholders.

## Handoff format

Return the generated page, component map, token dependencies, and validation report.

## Hard rules

Do not use a generic template shell. Preserve the screen purpose and source preview structure.
