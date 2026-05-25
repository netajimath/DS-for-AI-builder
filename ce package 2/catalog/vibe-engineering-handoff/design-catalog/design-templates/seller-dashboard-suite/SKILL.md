---
name: seller-dashboard-suite
description: |
  Product experience pack for Seller Dashboard. Marketplace seller command center for orders, fulfillment, inventory, pricing, payouts, and performance analytics.
triggers:
  - "seller-dashboard"
  - "seller dashboard"
  - "commerce"
  - "orders fulfillment desktop"
  - "seller command center desktop"
  - "payouts finance desktop"
  - "inventory listings desktop"
  - "analytics performance desktop"
  - "payouts finance fees"
od:
  mode: prototype
  surface: app
  scenario: commerce
  preview:
    type: html
    entry: example.html
  screens:
    - screens/orders-fulfillment-desktop.html
    - screens/seller-command-center-desktop.html
    - screens/payouts-finance-desktop.html
    - screens/inventory-listings-desktop.html
    - screens/analytics-performance-desktop.html
    - screens/payouts-finance-fees.html
    - screens/inventory-listings-pricing.html
    - screens/orders-fulfillment-returns.html
    - screens/seller-command-center-performance.html
  design_system:
    requires: true
    recommended:
      - seller-dashboard
  show_widget: true
  example_prompt: |
    Generate a Seller Dashboard experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Seller Dashboard Skill

This is a multi-screen Product Experience Pack. It should generate a connected product experience, not a single generic dashboard.

## Resource map

```text
seller-dashboard-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/
```

## Domain objects

Use domain-specific records from the uploaded screens and `sample-seller-dashboard-data.json`. Avoid generic records like Item 1, User 1, or Revenue Chart unless the uploaded product actually uses them.

## Workflow

1. Detect the product intent and select `seller-dashboard` as the design system.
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
