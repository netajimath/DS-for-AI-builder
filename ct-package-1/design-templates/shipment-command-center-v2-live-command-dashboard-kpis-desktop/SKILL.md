---
name: shipment-command-center-v2-live-command-dashboard-kpis-desktop
description: |
  Standalone screen template for Shipment Command Center - Live Dashboard within the Shipment Command Center V2 product experience.
triggers:
  - "live command dashboard kpis desktop"
  - "shipment command center v2"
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
      - shipment-command-center-v2
  show_widget: true
---

# Shipment Command Center - Live Dashboard

Use this standalone template when the user asks for this specific screen rather than the full Shipment Command Center V2 suite.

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
