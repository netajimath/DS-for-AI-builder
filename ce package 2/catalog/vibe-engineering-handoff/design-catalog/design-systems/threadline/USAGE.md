# ThreadLine Usage

## Read Order

1. `DESIGN.md` — aubergine sidebar + white canvas, noise-reducing philosophy.
2. Paste `:root {}` from `tokens.css` as first `<style>`.
3. Sidebar uses `--bg-sidebar` and `--text-sidebar*` tokens — these are separate from the page palette.
4. Teal brand `#1D9E75` for active states, cursor, online dots only. Amber for @mentions.

## Design Highlights

- Two-tone layout: `--bg-sidebar` aubergine sidebar + `--bg-page` white canvas.
- Active channel: teal left bar + `--bg-sidebar-active` (14% white overlay on aubergine).
- Bold channel names when unread (font-weight: 700). Regular weight when read.
- @mentions: `--mention-bg` amber background `#FFF8E6`. Never red.
- Message sender: always Inter 700 bold. Message body: 400 regular.
- Code blocks: `--font-mono` + `--bg-sunken` background.

## Do

- Bold unread channel names — it's the primary navigation signal.
- Sidebar: 260px with aubergine `#1A0034` background.
- Timestamps relative when < 1 day, absolute after — show on hover only.
- Reaction pills: neutral `--reaction-bg`, yours = `--brand-subtle` teal.

## Avoid

- Red for @mentions — use the warm amber `--mention-bg` instead.
- Animating incoming messages — disrupts reading.
- Showing action row on every message — reveal on hover only.
- Bold message body text — only sender names get bold treatment.
