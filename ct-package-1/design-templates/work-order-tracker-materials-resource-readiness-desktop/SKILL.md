---
name: work-order-tracker-materials-resource-readiness-desktop
description: |
  Standalone screen template for Materials &amp; Resource Readiness - OpsControl within the Work Order Tracker product experience.
triggers:
  - "materials resource readiness desktop"
  - "work order tracker"
  - "field-operations"
od:
  mode: prototype
  surface: page
  scenario: field-operations
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - work-order-tracker
  show_widget: true
---

# Materials &amp; Resource Readiness - OpsControl

Use this standalone template when the user asks for this specific screen rather than the full Work Order Tracker suite.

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
