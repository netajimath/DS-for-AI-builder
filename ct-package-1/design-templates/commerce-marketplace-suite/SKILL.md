---
name: commerce-marketplace-suite
description: |
  Generates a connected multi-screen commerce marketplace experience for homepage,
  product discovery, product listing, product detail, cart, checkout, and order tracking.
triggers:
  - commerce marketplace
  - ecommerce
  - online shopping
  - product listing
  - product detail
  - shopping cart
  - checkout
  - order tracking
  - marketplace homepage
  - multi seller marketplace
od:
  mode: prototype
  surface: app
  scenario: commerce-marketplace
  preview:
    type: html
    entry: example.html
  screens:
    - screens/commerce-homepage.html
    - screens/commerce-product-listing-page.html
    - screens/commerce-product-detail-page.html
    - screens/commerce-shopping-cart.html
    - screens/commerce-checkout-flow.html
    - screens/commerce-order-tracking.html
  design_system:
    requires: true
    recommended:
      - commerce-marketplace
  show_widget: true
  example_prompt: |
    Build a high-velocity commerce marketplace with homepage, product listing,
    product detail, shopping cart, checkout flow, and order tracking.
---

# Commerce Marketplace Suite Skill

## Resource map

```text
commerce-marketplace-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/
```

## Domain objects

- Product
- Category
- Seller
- Cart item
- Checkout step
- Payment method
- Delivery promise
- Order
- Shipment status
- Review and rating
- AI recommendation

## Workflow

1. Classify whether the prompt needs a full marketplace suite or one screen.
2. Select `commerce-marketplace` as the recommended design system.
3. Generate product discovery and conversion flows with real commerce objects.
4. Preserve pricing, delivery, rating, trust, and CTA hierarchy.
5. Validate mobile behavior, focus states, contrast, and checkout review states.

## Responsive rules

- Desktop homepage and PLP use multi-column layouts.
- Product detail uses gallery + buy box.
- Cart and checkout collapse into step-first mobile cards.
- Order tracking becomes a vertical progress timeline on mobile.

## Validation rules

- Never hide price, delivery cost, return policy, or checkout review.
- Do not rely on color alone for stock, delivery, discount, or payment state.
- Forms must include labels, focus states, errors, and review-before-submit.
- AI recommendations must be explainable and dismissible.

## Handoff format

Return complete HTML/CSS/React-ready structure with design tokens, screen list, state coverage, and data hooks.

## Hard rules

- Do not generate generic dashboards for commerce prompts.
- Do not use unrelated enterprise tables unless seller operations are requested.
- Do not make checkout a single irreversible action.
