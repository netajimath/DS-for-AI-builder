# Waveline — USAGE.md

## In one sentence
Music and podcast streaming: dark player UI with waveforms.

## Read order
1. `tokens.css` — embed `:root` first
2. `DESIGN.md` §2 Color, §5 Components
3. `components.html` — copy patterns directly

## Artifact kinds
- discover grid
- now playing
- library
- podcast player
- artist profile

## Token highlights
- **Brand**: `var(--brand)` = `#00BFFF`
- **Mono rule**: `font-family: var(--font-mono)` on play counts, durations, timestamps
- **Status**: always use the full triplet `--ok-fg/bg/bd`, etc.

## Dos
- Keep `--brand` to ≤ 3 appearances per viewport
- Use `--bg-sunken` for secondary card backgrounds
- Apply `--shadow-1` on all card surfaces

## Avoids
- light backgrounds; always use dark canvas (--bg-page is near-black)
- Never hardcode hex colours
- Never mix two systems' token files
