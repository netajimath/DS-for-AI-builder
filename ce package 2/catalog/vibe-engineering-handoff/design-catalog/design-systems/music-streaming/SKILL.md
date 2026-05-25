---
name: Music Streaming
id: music-streaming
category: Streaming
accent: #7C3AED
tokenConvention: vibe-v2
triggers: ["music", "music streaming", "audio streaming", "streaming", "artist", "playlist", "songs", "tracks"]
recommendedSuite: music-streaming-suite
---

# Music Streaming — Agent SKILL

## When to use
Activate this system when generating UI for: music-streaming, music streaming, audio, playlist.

## Token convention: vibe-v2
Key tokens: `--accent` (primary), `--bg`, `--surface`, `--fg`, `--fg-2`, `--muted`,
`--success`, `--warn`, `--danger`
Mono: `var(--font-mono)`

## Recommended template suite
`music-streaming-suite` — 9 screens. Load screens as layout reference.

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
