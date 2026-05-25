---
name: Shipment Command Center V2
id: shipment-command-center-v2
category: Logistics
accent: #1e3a8a
tokenConvention: vibe-v2
triggers: ["shipment v2", "shipment tracking", "freight tracking", "logistics tracking", "shipment command", "supply chain tracking", "delivery tracking"]
recommendedSuite: shipment-command-center-v2-suite
---

# Shipment Command Center V2 — Agent SKILL

## When to use
Activate this system when generating UI for: shipment-command-center-v2, shipment tracking, logistics v2, freight.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`shipment-command-center-v2-suite` — 10 screens. Load screens as layout reference.

## Artifact kinds
- shipment dashboard
- tracking detail
- route map
- freight list

## Hard rules
- All monetary, numeric, and ID values: `font-family: var(--font-mono)`  
- Use `--accent` for primary interactive elements — max 3 uses per viewport  
- Status always requires text label alongside colour — never colour alone  
- Never hardcode hex values; always use token variables  

## Validation checklist
- [ ] Token `:root` block is the first `<style>` declaration  
- [ ] No hardcoded colours in the output  
- [ ] Numeric data uses monospace token  
- [ ] Status indicators include text label  
- [ ] Brand/accent appears ≤ 3 times per viewport  
