# Enterprise DS Usage

Agent-facing package guide. Read this alongside `DESIGN.md` before generating any screen.

## Read Order

1. Read this file first to understand the package contract.
2. Read `DESIGN.md` for visual intent, constraints, and the three gear settings (enterprise ops · entertainment · commerce).
3. Paste the `:root {}` block from `tokens.css` as the **first `<style>`** in every artifact. Reference every value via `var(--name)` — never hard-code a hex or px value.
4. Check `component-library.json` for the component you need before building anything new. 248 components across 17 categories are pre-defined.
5. If the screen maps to a known pattern (dashboard, detail record, streaming home, commerce PLP), check `patterns.json` first and fill its required slots.
6. Use `components.html` for exact class names and CSS selectors. Use `components.manifest.json` for the compact component inventory.
7. Inspect `preview/` pages for a quick visual sanity check of the token layer.

## Design Highlights

- **One violet accent** (`var(--brand)` → `#5c2fcf`). Used on primary actions, active nav, and at most one accent moment per screen. Never decorative.
- **Three-level surface stack** — `--bg-page` (shell) → `--bg-surface` (cards) → `--surface-warm` (table headers, code wells). Never invert the order.
- **Three font families with strict roles** — Manrope for headings only (`≥ 18px`), Inter for all UI/body, JetBrains Mono for every numeric value, ID, timestamp, and code block. The mono rule is brand identity, not optional formatting.
- **Five semantic status families** — `--ok-*`, `--warn-*`, `--err-*`, `--crit-*`, `--info-*`. Every status indicator uses the full triplet: `fg` (text/icon) + `bg` (fill) + `bd` (border). Never communicate status by color alone.
- **Compact density default** — data tables, forms, and dashboards default to compact row heights. Override to comfortable only for reading-first surfaces.
- **Seven themes** — `violet-light` (default), `violet-dark`, `blue-light`, `blue-dark`, `orange-light`, `orange-dark`, `neutral-dark`. Apply with `data-theme="<name>"` on `<html>`. All themes share the same component layer; only color and shadow tokens change.
- **Platform overrides** — `data-platform="ios"` and `data-platform="android"` apply automatically from `tokens.css`. iOS gets 44pt targets and squircle radius; Android gets M3 heights and pill radius.

## Do

- Paste the `tokens.css` `:root {}` block verbatim as the first `<style>` in every artifact before writing any component CSS.
- Use `var(--brand)` exactly once per primary action, once for the active nav indicator, and at most once more per viewport. Three is the ceiling.
- Apply `var(--font-mono)` to every price, reference number, percentage-in-column, timestamp, and code block — without exception.
- Use the status triplet pattern: `color: var(--ok-fg); background: var(--ok-bg); border: 1px solid var(--ok-bd)` plus an icon or text label.
- Match radius by component class: `--radius-control` for inputs and buttons, `--radius-card` for panels, `--radius-overlay` for modals.
- Default to compact density for all data-heavy screens. Use `data-density="comfortable"` only for reading-first flows.
- Write mobile-first CSS: default styles for 380px, then layer `min-width` overrides.
- On mobile viewports: convert data tables → card lists, modals → bottom sheets, side nav → drawer.
- Use the component from `component-library.json` if it exists. Do not invent a new element when one is defined.

## Avoid

- **Never** use a raw hex value or raw px measurement in component markup — everything goes through `var(--*)`.
- Avoid using `--ref-color-*` primitive tokens in component markup. Map to semantic tokens (`--brand`, `--bg-surface`, etc.) instead.
- Avoid more than three `var(--brand)` uses per viewport — it collapses hierarchy.
- Avoid using `--crit-*` tokens for ordinary errors. Reserve critical for SLA-breach and P0 incidents; use `--err-*` for validation failures.
- Avoid Manrope at body sizes (below 18px) — it reads as a display font miscast as text.
- Avoid ALL CAPS on body copy or headings. Sentence case everywhere; uppercase only for ≤ 2-word badge labels with `letter-spacing ≥ 0.06em`.
- Avoid `--shadow-3` on flat cards — it makes the layout look broken. `--shadow-3` is for modals and full overlays only.
- Avoid comfortable density on data tables — it makes tools look like presentations.
- Avoid decorative gradients on UI chrome. Named gradients (`--gradient-brand-hero` etc.) are for hero surfaces and charts only.
- Avoid `outline: none` without providing `box-shadow: var(--focus-ring)` — it breaks keyboard accessibility.
