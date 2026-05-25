# LMS Platform Usage

## Read Order
1. `DESIGN.md` — progress-forward, encouraging design philosophy.
2. Paste `:root {}` from `tokens.css`.
3. Quiz scores, completion percentages, lesson IDs, certificate IDs → `--font-mono`.
4. Status backgrounds: `--complete` green, `--in-progress` azure, `--locked` gray.

## Design Highlights
Royal Azure `#4169E1` for progress rings, CTAs, active states.
Show progress everywhere — learners are motivated by advancement.
Progress bar: brand fill on sunken track, animated on first render.
Locked content: neutral gray, not red — it's aspirational, not forbidden.

## Do
Celebrate completions prominently — certificate preview immediately.
Show streak counters and completion percentages on dashboards.
Quiz: one question per view, centered, max 640px.

## Avoid
Red for locked/unavailable content — use neutral gray.
Hiding progress data — every percentage matters to learners.
