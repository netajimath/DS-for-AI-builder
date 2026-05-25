# CodeVault

> **Category:** Developer tools · Code collaboration
> **Tagline:** Every line has a story.

CodeVault is where code lives, changes, and gets reviewed. The design
language is developer-native and information-dense: mono everywhere data
lives, tight spacing, precise diff colors, and a chrome that steps back
so the code can step forward.

## 1. Brand essence

Developers spend hours inside CodeVault. The UI must not demand attention.
Everything is a neutral until it means something — the brand blue appears
only when action is required. Code diffs use green/red by convention; these
are never overridden for aesthetic reasons.

## 2. Color

**Brand `#0969DA`** — used on primary CTAs, PR review button, branch
name links, and active tab underlines. Max 2 uses per viewport section.

**Slate canvas `#F6F8FA`** — the standard GitHub-family slate.
**Surface `#FFFFFF`** — code files, PR descriptions, issue bodies.
**Dark `#0D1117`** — dark mode base; also used for code block backgrounds.

**Diff colors (never change):**
- Added lines: `--diff-add-bg` `#E6FFEC` with line highlight `#CCFFD8`
- Removed lines: `--diff-del-bg` `#FFEBE9` with line highlight `#FFDCD7`

## 3. Typography

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| UI labels | Inter | 400/500 | All navigation, descriptions |
| Code | JetBrains Mono | 400 | All source code, diffs, terminals |
| Line numbers | JetBrains Mono | 400 | Diff gutter, always `--text-tertiary` |
| Commit hashes | JetBrains Mono | 500 | Always truncated to 7 chars |
| File paths | JetBrains Mono | 400 | `--text-secondary` |

**Rules:**
- Every commit hash: 7-char mono. Never spell out full 40-char SHA in UI.
- File paths and branch names: always mono.
- Code blocks: always `--bg-sunken` or `--bg-dark` (dark theme), never white.

## 4. Space & layout

- Sidebar: 240px, repo file tree.
- PR diff: full-width, 2-column (old | new) at desktop, unified at mobile.
- Commit row: 44px. File row: 36px.
- Code line height: 1.45 (tighter than prose for scanning diffs).

## 5. Components

**Repo card** — org avatar + repo name (brand link) + description + stars +
forks + language dot + last updated (mono, relative time).

**PR review card** — title + author avatar + branch (mono) + merge target
(mono) + status badge + review count + checks row.

**Diff hunk** — line numbers (mono, `--text-tertiary`) + diff markers
(+/-) + code content. Added lines: `--diff-add-bg`. Removed: `--diff-del-bg`.

**Commit row** — commit message + author + hash (7-char mono, brand link)
+ timestamp (mono, relative).

**CI status check** — check name + status icon + duration (mono) + expand.

**Branch pill** — mono, small, `--bg-sunken`, with a branch icon.

## 6. Motion

- File tree expand: 100ms height transition.
- PR status badge: no animation — status should feel stable, not dynamic.
- Diff line expand: 120ms.

## 7. Do / Don't

**Do:**
- Right-align line numbers in diffs. Left-align code. Never break this.
- Always show the branch name in mono, prefixed with a branch icon.
- Show relative time ("3 hours ago") alongside absolute on hover tooltip.

**Don't:**
- Use decorative colors on code syntax highlighting — system syntax themes handle that.
- Round commit hashes — 7 chars exactly, always mono.
- Show the full 40-char SHA anywhere in the UI.

## 8. Accessibility

- Diff colors (green/red) must also have `+` / `-` markers for color-blind users.
- PR status must include text, not just a colored dot.
- Code blocks must be keyboard-scrollable.

## 9. Voice & copy

Precise, terse. "2 files changed, 14 insertions, 3 deletions."
Not "Great job! You updated some files." PRs: "Ready to merge" not "Looking good!"
