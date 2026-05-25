# ThreadLine

> **Category:** Communication · Team messaging
> **Tagline:** Less noise. More signal.

ThreadLine brings teams together in channels, threads, and direct messages.
The design splits personality: an aubergine sidebar holds the structure
(channels, DMs, apps), while a pure white main panel is the reading and
writing surface. The brand teal appears only at the cursor, in active
states, and in notification indicators.

## 1. Brand essence

ThreadLine fights notification fatigue. The design helps people find
signal in the noise — threading keeps conversations together, mentions
are amber-highlighted (not red, which reads as error), and unread counts
are calm. Aubergine authority in the sidebar; white clarity in the canvas.

## 2. Color

**Sidebar — Deep Aubergine `#1A0034`**
The structural shell. White text at 72% opacity for inactive items,
100% for active. Hover: 8% white overlay. Active: 14% white overlay.

**Brand accent — Teal `#1D9E75`**
Active channel indicator (left bar), typing cursor, your own avatar ring,
read-receipt ticks, online status dot. Max 2 visible uses per panel.

**Mention highlight — `--mention-bg` `#FFF8E6`** — warm amber. @mentions
highlighted in this warm yellow-white. Never red (that's error territory).

**Reaction background — `--reaction-bg` `#F3F3F3`** — neutral gray for
emoji reaction pills; active reaction (you reacted): `--brand-subtle`.

## 3. Typography

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Channel name (sidebar) | Inter | 400 | Inactive channel |
| Channel name (active) | Inter | 700 | Bold when active or unread |
| Message sender | Inter | 700 | Always bold |
| Message body | Inter | 400 | 15px / 1.5 line-height |
| Timestamp | Inter | 400 | 11px, `--text-tertiary` |
| Code | JetBrains Mono | 400 | Inline and block code |

**Rules:**
- Bold the channel name in sidebar when there are unread messages.
- Sender name is always bold (700), same size as message body.
- Never bold the message body itself — only sender name.
- Timestamps: relative when < 1 day, absolute after.

## 4. Space & layout

- Sidebar: 260px, `--bg-sidebar`.
- Message thread: fill remaining width.
- Message row: 8px top padding, avatar 36px, 12px gap.
- Code blocks: `--bg-sunken`, mono 13px, 12px padding.
- Composer: fixed at bottom of thread, border-top 1px.

## 5. Components

**Channel item** — # prefix + name + unread count badge (bold when unread).
Active: teal left bar + `--bg-sidebar-active`.

**Message row** — avatar (36px, circular) + sender (bold) + timestamp +
body text. Hover shows reaction picker + more actions.

**Thread reply** — indented under parent message with a vertical connector.
Reply count badge on parent.

**Emoji reaction** — pill with emoji + count. Your reaction: `--brand-subtle`
background. Hover on any reaction: add yours.

**Mention** — `@username` in `--mention-bg` amber highlight, teal color.

**Huddle bar** — fixed bottom of sidebar, shows who's in call.

**Composer** — contenteditable with formatting toolbar (hidden until
text selected). Send button: active when text present.

## 6. Motion

- Unread channel appears: no animation — it's information, not drama.
- Thread open: 180ms slide from right.
- Reaction add: scale 0.8→1, 120ms.
- Message send: send button scale press.

## 7. Do / Don't

**Do:**
- Bold unread channel names — this is the core navigation signal.
- Amber for @mentions — warm, important, not alarming.
- Show timestamp on message hover, not permanently.
- Thread replies stay collapsed until clicked.

**Don't:**
- Use red for mentions or notifications (that's error state).
- Show notification badges on every channel — only unread ones.
- Animate incoming messages — sudden movement disrupts reading.

## 8. Accessibility

- Sidebar color contrast: white text on `#1A0034` = 12.8:1 ✓
- Reaction pills must be keyboard-operable.
- @mention highlights must not rely on color alone — include bold styling.

## 9. Voice & copy

Calm and direct. "3 new messages in #engineering."
Not "You have unread notifications! Check them out!"
Channels: descriptive kebab-case. "#q2-planning" not "#Q2 Planning".
