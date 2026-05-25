---
name: performance-review-hr-calibration-reports-admin-desktop
description: |
  Standalone screen template for HR Calibration Dashboard | Talent Growth within the Performance Review product experience.
triggers:
  - "hr calibration reports admin desktop"
  - "performance review"
  - "hr"
od:
  mode: prototype
  surface: page
  scenario: hr
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - performance-review
  show_widget: true
---

# HR Calibration Dashboard | Talent Growth

Use this standalone template when the user asks for this specific screen rather than the full Performance Review suite.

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
