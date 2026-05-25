---
name: Clinical Care Operations Hub
id: clinical-care-operations-hub
category: Healthcare
accent: #0F766E
tokenConvention: vibe-v2
triggers: ["clinical-care-operations-hub", "clinical", "care ops", "patient management", "hospital"]
recommendedSuite: clinical-care-operations-hub-suite
---

# Clinical Care Operations Hub — Agent SKILL

## When to use
Activate this system when generating UI for: clinical-care-operations-hub, clinical, care ops, patient management.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`clinical-care-operations-hub-suite` — 8 screens. Load screens as layout reference.

## Artifact kinds
- patient dashboard
- clinical detail
- appointment list
- vitals monitor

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
