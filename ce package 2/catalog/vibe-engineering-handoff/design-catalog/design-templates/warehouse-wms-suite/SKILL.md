---
name: Warehouse WMS
suite: warehouse-wms-suite
triggers: ["warehouse", "WMS", "inbound", "outbound", "pick list", "inventory"]
---

# Warehouse WMS — Template Suite SKILL

## Triggers
Use this suite when generating UI for: warehouse, WMS, inbound, outbound, pick list, inventory

## Screens in this suite
See source-map.json for the full list of screens and their viewport types.

## Hard rules
- Always show location in monospace
- Variance = highlight in amber (short) or red (no receive)

## Token contract
Load `design-systems/warehouse-wms/tokens.css` and `vibe-ds.json` alongside this suite.
