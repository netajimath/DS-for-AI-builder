# CodeVault Usage

## Read Order

1. `DESIGN.md` — developer-native philosophy, diff color conventions.
2. Paste `:root {}` from `tokens.css` as first `<style>`.
3. All code, file paths, branch names, commit hashes, line numbers → `--font-mono`.
4. Diff colors (`--diff-add-bg`, `--diff-del-bg`) are sacred — never override them.

## Design Highlights

- CodeVault blue `#0969DA` on primary actions and branch name links only.
- Commit hashes: exactly 7 chars, mono, always. Never the full SHA.
- Diff: green = added (`--diff-add-bg`), red = removed (`--diff-del-bg`), always with +/- markers.
- Slate canvas `#F6F8FA` — the standard developer-tool neutral.
- Compact everywhere — code tools demand density.

## Do

- Show branch names with a branch icon, always mono.
- CI check rows: icon + name + duration (mono) + status badge.
- Right-align line numbers in diff gutter, `--text-tertiary`.
- Relative timestamps in lists ("3h ago"); absolute on hover tooltip.

## Avoid

- Decorative colors on syntax — that's for editor themes, not the system.
- Full 40-char commit SHAs anywhere in the UI.
- Animations on PR status badges — status must feel stable.
