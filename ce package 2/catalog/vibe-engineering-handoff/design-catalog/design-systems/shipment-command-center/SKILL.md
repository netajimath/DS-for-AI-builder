---
name: Shipment Command Center
id: shipment-command-center
category: Logistics
accent: #2563eb
tokenConvention: vibe-v2
triggers: ["shipment-command-center", "shipment", "logistics", "tracking", "freight", "command center"]
recommendedSuite: shipment-command-center-suite
---

# Shipment Command Center — Agent SKILL

## When to use
Activate this system when generating UI for: shipment-command-center, shipment, logistics, tracking.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`shipment-command-center-suite` — 9 screens. Load screens as layout reference.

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
