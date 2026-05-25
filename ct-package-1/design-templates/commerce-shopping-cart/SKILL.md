---
name: commerce-shopping-cart
description: |
  Standalone Commerce Marketplace screen template for Shopping Cart.
triggers:
  - shopping cart
  - commerce
  - marketplace
  - ecommerce
  - shopping
od:
  mode: prototype
  surface: page
  scenario: commerce-marketplace
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - commerce-marketplace
  show_widget: true
  example_prompt: |
    Generate a Shopping Cart screen for a modern commerce marketplace.
---

# Shopping Cart

## Workflow

Use this template when the user asks specifically for Shopping Cart.

## Responsive rules

Keep the marketplace shell, product/trust/checkout hierarchy, and mobile-friendly commerce behavior.

## Validation rules

Preserve accessibility, visible pricing, delivery/trust information, and reviewable actions.

## Handoff format

Return implementation-ready HTML/CSS/React structure using `commerce-marketplace` tokens.

## Hard rules

Do not convert this page into a generic dashboard.
