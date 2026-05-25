# NexHub Usage

## Read Order

1. `DESIGN.md` — understand the content-first, serif-editorial language.
2. Paste `:root {}` from `tokens.css` as first `<style>`.
3. Lora serif only for H1/H2/H3 inside the document editor. All UI = Inter.
4. The editor max-width is 680px centered. Don't break this.

## Design Highlights

- Cerulean `#2A9FBF` for cursor, active states, and interactive highlights only.
- Lora for page titles; Inter for everything else (sidebar, toolbar, modals, metadata).
- Canvas `#FAFAF8` — warm off-white reduces eye strain for long writing sessions.
- Page sidebar: 240px, `--bg-sunken`, active page has cerulean left bar.
- Block rows: 3px vertical padding. Never compact like a data table.

## Do

- Keep document editor at max 680px centered with generous side padding.
- Show block type handle and action menu on hover, not permanently.
- In database views: right-align number columns, left-align text columns.
- Every page needs an icon (emoji or upload) — aids visual scanning.

## Avoid

- Using Lora in sidebar, toolbar, modals, or any non-editor context.
- Animating typing or individual block renders — disrupts writing flow.
- Showing toolbar buttons permanently — reveal only on text selection or block hover.
- Indenting page titles more than 3 levels in the sidebar tree.
