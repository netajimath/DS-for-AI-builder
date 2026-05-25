---
name: Leave Management
id: leave-management
category: HR
accent: #16a34a
tokenConvention: vibe-v2
triggers: ["leave-management", "leave", "time-off", "absence management", "HR"]
recommendedSuite: leave-management-suite
---

# Leave Management — Agent SKILL

## When to use
Activate this system when generating UI for: leave-management, leave, time-off, absence management.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`leave-management-suite` — 9 screens. Load screens as layout reference.

## Artifact kinds
- HR dashboard
- employee directory
- leave management
- payroll run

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
