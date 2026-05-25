---
name: Procurement OS
id: procurement-os
category: Procurement
accent: #0F766E
tokenConvention: vibe-v2
triggers: ["procurement OS", "procurement platform", "purchase order", "sourcing", "RFQ", "vendor management", "procurement workflow"]
recommendedSuite: procurement-os-suite
---

# Procurement OS — Agent SKILL

## When to use
Activate this system when generating UI for: procurement-os, procurement, purchasing, sourcing.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`procurement-os-suite` — 10 screens. Load screens as layout reference.

## Artifact kinds
- PO list
- vendor directory
- spend analytics
- RFQ workspace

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
