# RideSwift Usage

## Read Order

1. `DESIGN.md` — black-first, geo-forward philosophy.
2. Paste `:root {}` from `tokens.css` as first `<style>`. This is a dark system by default.
3. Map fills the full viewport. UI elements overlay on top.
4. Pacific Cyan `#1CA9C9` for the primary action and active states only.

## Design Highlights

- Pure black `#000000` canvas — not dark gray, not navy. Black.
- Pacific Cyan for primary CTA, ETA ring, active car type, driver marker only.
- Surge pricing: always `--surge-bg` amber `#FFB800`. Never red.
- ETA: 48px Inter 700 white. The single most important number on screen.
- Fare amounts: tabular-nums, right-aligned, Inter 600.
- Black on cyan (`#000` on `#1CA9C9`) meets WCAG AA at 6.1:1.

## Do

- Keep map visible behind all UI elements — never full-screen UI blocking map.
- Bottom sheet for driver details, fare breakdown — slide up from bottom.
- License plates: uppercase Inter 700, 0.1em letter-spacing.
- Surge indicator: amber badge, calm tone ("1.4× surge"), never alarming.

## Avoid

- Using red for surge pricing — creates unnecessary alarm. Use amber.
- Showing fare breakdowns during the request flow — show after trip only.
- Adding glow or neon effects to the cyan accent.
- Dark gray backgrounds — use true black (`#000000`) for the canvas.
