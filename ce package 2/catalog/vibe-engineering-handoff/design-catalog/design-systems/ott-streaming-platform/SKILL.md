---
name: OTT Streaming Platform
id: ott-streaming-platform
category: Streaming
accent: #2563EB
tokenConvention: vibe-v2
triggers: ["ott-streaming-platform", "OTT", "video streaming", "TV", "movies", "content"]
recommendedSuite: ott-streaming-platform-suite
---

# OTT Streaming Platform — Agent SKILL

## When to use
Activate this system when generating UI for: ott-streaming-platform, OTT, video streaming, TV.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`ott-streaming-platform-suite` — 10 screens. Load screens as layout reference.

## Artifact kinds
- home discovery
- player view
- library
- creator studio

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
