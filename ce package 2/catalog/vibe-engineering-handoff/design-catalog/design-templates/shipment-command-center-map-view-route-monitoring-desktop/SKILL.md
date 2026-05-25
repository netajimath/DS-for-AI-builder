---
name: shipment-command-center-map-view-route-monitoring-desktop
description: |
  Standalone screen template for Control Tower | Global Logistics Monitoring within the Shipment Command Center product experience.
triggers:
  - "map view route monitoring desktop"
  - "shipment command center"
  - "logistics"
od:
  mode: prototype
  surface: page
  scenario: logistics
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - shipment-command-center
  show_widget: true
---

# Control Tower | Global Logistics Monitoring

Use this standalone template when the user asks for this specific screen rather than the full Shipment Command Center suite.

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
