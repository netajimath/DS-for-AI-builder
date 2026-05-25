---
name: Procurement DS
suite: procurement-ds-suite
triggers: ["procurement", "purchase order", "PO", "vendor", "spend", "RFQ", "supplier"]
---

# Procurement DS — Template Suite SKILL

## Triggers
Use this suite when generating UI for: procurement, purchase order, PO, vendor, spend, RFQ, supplier

## Screens in this suite
See source-map.json for the full list of screens and their viewport types.

## Hard rules
- All monetary values in monospace
- Approval chain must be sequential, not parallel

## Token contract
Load `design-systems/procurement-ds/tokens.css` and `vibe-ds.json` alongside this suite.
