---
name: seller-dashboard-orders-fulfillment-returns
description: |
  Standalone screen template for Marketplace Growth - Orders &amp; Fulfillment within the Seller Dashboard product experience.
triggers:
  - "orders fulfillment returns"
  - "seller dashboard"
  - "commerce"
od:
  mode: prototype
  surface: page
  scenario: commerce
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - seller-dashboard
  show_widget: true
---

# Marketplace Growth - Orders &amp; Fulfillment

Use this standalone template when the user asks for this specific screen rather than the full Seller Dashboard suite.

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
