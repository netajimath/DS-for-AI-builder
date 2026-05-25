---
name: seller-dashboard-analytics-performance-desktop
description: |
  Standalone screen template for Marketplace OS | Analytics &amp; Growth within the Seller Dashboard product experience.
triggers:
  - "analytics performance desktop"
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

# Marketplace OS | Analytics &amp; Growth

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
