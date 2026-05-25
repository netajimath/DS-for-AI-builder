---
name: Live Sports Experience Hub
id: live-sports-experience-hub
category: Sports
accent: #0F172A
tokenConvention: vibe-v2
triggers: ["live-sports-experience-hub", "live sports", "match center", "scores", "sports media"]
recommendedSuite: live-sports-experience-hub-suite
---

# Live Sports Experience Hub — Agent SKILL

## When to use
Activate this system when generating UI for: live-sports-experience-hub, live sports, match center, scores.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`live-sports-experience-hub-suite` — 10 screens. Load screens as layout reference.

## Artifact kinds
- dashboard
- detail view
- data table
- form
- list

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
