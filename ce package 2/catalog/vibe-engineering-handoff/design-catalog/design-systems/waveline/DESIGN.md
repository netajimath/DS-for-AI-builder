# Waveline

> **Category:** Entertainment · Music streaming
> **Tagline:** Every beat, your way.

Waveline is where music lives. A dark-first streaming platform that puts
artists at the centre, gives every genre its own visual personality, and
lets users disappear into listening without UI friction. Electric teal
on midnight — the accent is the music, not the chrome.

---

## 1. Brand essence

Waveline has one job: get out of the way and let the music speak.
The UI is a stage, not the act. Dark backgrounds make album art pop.
Teal is the pulse — it appears at the play button, the active track,
the waveform progress. Everywhere else, the UI is near-invisible.

---

## 2. Color

**Accent — Electric teal `#00C4AA`**
Used on: play/pause button, active track indicator, waveform progress,
active sidebar item, follow button. Maximum 2 uses per visible screen.
On dark backgrounds, teal has natural luminosity — never add glow effects.

**Midnight `#0D0D14`** — page canvas. Deep but not pure black.
**Deep surface `#161621`** — cards, sidebars, panels.
**Elevated surface `#1E1E2D`** — hover states, nested panels, context menus.

**Typography on dark:** `--text-primary` (`#F0EEF8`) is a soft warm-white, not
pure `#FFF`. `--text-secondary` (`#9490B0`) for metadata (artist, album, year).
`--text-tertiary` (`#5E5A78`) for timestamps, track numbers, inactive items.

**Status on dark surfaces:**  
Status colors are brighter to maintain contrast on dark: ok `#22C55E`,
warn `#F59E0B`, danger `#F87171`. Status backgrounds are deeply saturated
near-black fills (not washed-out light-on-dark).

---

## 3. Typography

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Artist / album hero | Space Grotesk | 700 | Hero names, album titles |
| Section heading | Space Grotesk | 500 | "New releases", "Your mix" |
| UI body | Inter | 400/500 | Track titles, artist names |
| Metadata | Inter | 400 | Duration, BPM, year, genre |
| Time / timestamp | Inter | 500 | Playback position, mono-spacing |

**Rules:**  
- `--font-display` (Space Grotesk) for artist names and section headers.
- `--font-body` (Inter) for all track rows, queue, search results.
- Playback timestamps (`0:00 / 3:47`) use tabular-nums but NOT mono —
  they need to feel like part of the player, not a data table.
- Track numbers: `--text-tertiary` colour, right-padded with spaces to align in
  a narrow column (no mono).

---

## 4. Space & layout

- Sidebar: 240px fixed, `--bg-page` fill, no border (merges with page).
- Content: fills remaining width, max 1440px, 24px gutters.
- Track row: 48px height, 16px horizontal padding.
- Album card: 180px × 180px image + 36px label area below.
- Player bar: 72px fixed at viewport bottom, above all content.

---

## 5. Components

**Track row** — track number (meta) + album thumb (40×40) + title + artist
(muted) + duration (meta, right-aligned). On hover: play button replaces
number. Active track: all text shifts to `--brand`.

**Album card** — square image with `--radius-card`, 4px gap, title (body/500),
artist (muted/400). On hover: play overlay appears (semi-opaque teal circle).

**Player bar** — fixed bottom: left (thumb+track+artist), centre (controls+
waveform), right (volume+queue). Always visible. Background `--bg-surface` with
top 1px `--border`.

**Waveform** — SVG bar chart at 3px wide bars, 4px gap. Played portion fills
`--brand`, unplayed fills `--border`. Never animated in CSS — use JS RAF.

**Artist hero** — full-width image with gradient overlay to `--bg-page` at bottom.
Artist name in Space Grotesk 700 large, follower count in muted below.

---

## 6. Motion

- Track hover: 80ms, play icon cross-fades with track number.
- Like/heart: scale 1→1.3→1, 180ms, spring-like.
- Context menu: slide-up 150ms from click point.
- Waveform scrub: immediate, no easing (feels laggy otherwise).

---

## 7. Do / Don't

**Do:**
- Let album art dominate. Large, unclipped, unfiltered.
- Keep the player bar permanent. Music must never stop because a user navigated.
- Show artist, album, and year together — context gives tracks meaning.

**Don't:**
- Animate the waveform with CSS transitions — it looks broken at high FPS.
- Use teal on more than 2 elements simultaneously — it becomes noise.
- Show a loading spinner for track preview — start instantly or not at all.

---

## 8. Voice & copy
Warm, music-passionate. "Now playing." Skip confirmation dialogs for low-stakes actions. CTAs: "Play" not "Begin playback."

## 9. Accessibility

- All text on dark backgrounds must hit 4.5:1. `--text-primary` on `--bg-page` = 14.2:1 ✓.
- `--text-tertiary` on `--surface-warm` = 3.8:1 — only use for non-interactive labels.
- Player controls need full keyboard support (space=play, arrows=scrub).
- Reduced motion: disable waveform animation, disable heart scale.
