# NexHub

> **Category:** Productivity · Collaboration
> **Tagline:** Think together. Build anything.

NexHub is the workspace where teams write, plan, and build — all in one
place. The design language is content-first and calm. Lora serif for
page titles gives every document a sense of authorship and permanence.
Cerulean as the brand color signals clarity and focus without urgency.

## 1. Brand essence

NexHub's one job is to disappear. When people are deep in a document
or a database, the UI should feel like paper — present but invisible.
The brand color appears at the cursor, in active states, and in
interactive moments. Everywhere else: warm white, soft borders, quiet type.

## 2. Color

**Brand — Cerulean `#2A9FBF`**
Used on: cursor/caret, active page in sidebar, selected block outline,
hover link underline, inline command palette highlight. Max 2 uses per view.

**Canvas `#FAFAF8`** — warm off-white. Not pure white — slightly warm to
reduce eye strain during long writing sessions.
**Surface `#FFFFFF`** — page editor background. Pure white so the text
looks like a real document.
**Sunken `#F3F3EF`** — inline code, table headers, callout backgrounds.

## 3. Typography

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Page title | Lora (serif) | 600 | H1 page headings only |
| Section heading | Lora | 400 | H2/H3 in document body |
| UI / navigation | Inter | 400/500 | All sidebar, toolbar, metadata |
| Inline code | JetBrains Mono | 400 | Code spans, formulas, IDs |
| Database values | Inter | 400 | Table cell content |

**Rules:**
- Lora only for document headings inside the editor. Never in sidebar, toolbar, or modals.
- Body text: Inter 15px / 1.75 line-height — generous for readability.
- Database column headers: Inter 11px uppercase, `--text-tertiary`.

## 4. Space & layout

- Sidebar: 240px, `--bg-sunken`, no border.
- Editor: max 680px centered, 48px side padding on desktop.
- Block padding: 3px top/bottom for comfortable density.
- Database row: 34px.

## 5. Components

**Page sidebar** — workspace name + icon, nested pages with chevrons,
starred pages, private pages. Active page: cerulean left bar + subtle bg.

**Block types** — paragraph, H1-H3 (Lora), bullet list, numbered list,
toggle/callout, inline code, database embed, divider.

**Inline command palette** — `/` triggered, fuzzy-search list of block
types, icons per type, keyboard shortcut shown right-aligned.

**Database views** — table (columns + rows), board (kanban), gallery
(card grid), list (condensed rows), calendar.

**Page header** — cover image (full-bleed, 180px) + emoji icon (48px) +
title (Lora) + property pills (tags, owner, date).

## 6. Motion

- Block hover: 60ms, faint `--bg-sunken` background on the block row.
- Sidebar toggle: 200ms slide.
- Command palette: 120ms fade + slight downward translate.
- No transition on typing — instant character rendering always.

## 7. Do / Don't

**Do:**
- Keep the editor at max 680px. Wide text is hard to read; NexHub respects that.
- Show page icons (emoji) alongside every page title — they aid quick visual scanning.
- In database tables, right-align numbers, left-align text — standard table convention.

**Don't:**
- Use Lora in the sidebar — it clashes with the workspace UI feel.
- Animate individual block renders — it interrupts writing flow.
- Show toolbar buttons unless the user has selected text or hovered a block.

## 8. Voice & copy

Minimal, functional, occasionally warm. "Untitled" as default page title —
never "New Document 1". Empty state: "Press / to add content."

## 9. Accessibility

- Editor must be fully keyboard-operable (arrows, Tab, Enter, Escape, Backspace).
- Block selection must show a visible outline (cerulean, 2px).
- Command palette items need aria-selected, role="option".
