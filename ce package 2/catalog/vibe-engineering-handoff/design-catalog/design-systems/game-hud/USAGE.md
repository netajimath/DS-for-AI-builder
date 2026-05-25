# Game HUD Usage

## Read Order
1. Paste `:root {}` from `tokens.css` as first `<style>`.
2. Scores, KDAs, cooldowns, ping → `--font-mono`.

## Design Highlights
Electric Indigo `#6F00FF`. Dark system by default.

## Do
Low-opacity semi-transparent HUD.
Flash on score/kill events.

## Avoid
Solid opaque backgrounds on HUD overlays.
Animating cooldown timer text.
