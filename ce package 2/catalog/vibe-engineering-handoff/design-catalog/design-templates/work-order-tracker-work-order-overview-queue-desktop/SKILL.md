---
name: work-order-tracker-work-order-overview-queue-desktop
description: |
  Standalone screen template for Work Order Overview Queue Desktop within the Work Order Tracker product experience.
triggers:
  - "work order overview queue desktop"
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

# Work Order Overview Queue Desktop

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
