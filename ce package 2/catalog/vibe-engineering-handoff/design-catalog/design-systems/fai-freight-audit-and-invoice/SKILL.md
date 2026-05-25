---
name: FAI — Freight Audit and Invoice
id: fai-freight-audit-and-invoice
category: Logistics
accent: #0f766e
tokenConvention: vibe-v2
triggers: ["fai-freight-audit-and-invoice", "freight audit", "invoice", "FAI", "logistics", "billing"]
recommendedSuite: fai-freight-audit-and-invoice-suite
---

# FAI — Freight Audit and Invoice — Agent SKILL

## When to use
Activate this system when generating UI for: fai-freight-audit-and-invoice, freight audit, invoice, FAI.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`fai-freight-audit-and-invoice-suite` — 10 screens. Load screens as layout reference.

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
