---
name: Asset Maintenance
id: asset-maintenance
category: Operations
accent: #0891b2
tokenConvention: vibe-v2
triggers: ["asset-maintenance", "asset management", "CMMS", "maintenance", "equipment"]
recommendedSuite: asset-maintenance-suite
---

# Asset Maintenance — Agent SKILL

## When to use
Activate this system when generating UI for: asset-maintenance, asset management, CMMS, maintenance.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`asset-maintenance-suite` — 10 screens. Load screens as layout reference.

## Artifact kinds
- command center
- task queue
- detail view
- analytics dashboard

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
