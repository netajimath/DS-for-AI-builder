---
name: Video Platform
id: video-platform
category: Media
accent: #111827
tokenConvention: vibe-v2
triggers: ["video-platform", "video platform", "creator", "content", "studio"]
recommendedSuite: video-platform-suite
---

# Video Platform — Agent SKILL

## When to use
Activate this system when generating UI for: video-platform, video platform, creator, content.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`video-platform-suite` — 20 screens. Load screens as layout reference.

## Artifact kinds
- section front
- article page
- live feed
- editorial dashboard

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
