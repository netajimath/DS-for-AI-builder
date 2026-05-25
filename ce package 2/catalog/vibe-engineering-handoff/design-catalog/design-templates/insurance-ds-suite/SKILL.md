---
name: Insurance DS
suite: insurance-ds-suite
triggers: ["insurance", "policy", "claim", "underwriting"]
---

# Insurance DS — Template Suite SKILL

## Triggers
Use this suite when generating UI for: insurance, policy, claim, underwriting

## Screens in this suite
See source-map.json for the full list of screens and their viewport types.

## Hard rules
- Always show loss ratio alongside premium written
- Risk score: low=green, medium=amber, high=red

## Token contract
Load `design-systems/insurance-ds/tokens.css` and `vibe-ds.json` alongside this suite.
