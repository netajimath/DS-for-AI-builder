---
name: Marketing Landing Page
id: marketing-landing-page
category: Marketing
accent: #f97316
tokenConvention: vibe-v2
triggers: ["marketing-landing-page", "landing page", "marketing", "campaigns", "CRO", "web"]
recommendedSuite: marketing-landing-page-suite
---

# Marketing Landing Page — Agent SKILL

## When to use
Activate this system when generating UI for: marketing-landing-page, landing page, marketing, campaigns.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`marketing-landing-page-suite` — 20 screens. Load screens as layout reference.

## Artifact kinds
- landing page
- campaign dashboard
- A/B test view
- analytics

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
