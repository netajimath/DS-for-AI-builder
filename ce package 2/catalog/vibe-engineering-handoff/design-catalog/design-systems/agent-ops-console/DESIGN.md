# Agent OPS Console

> **Category:** AI Ops
> **Tagline:** Command your AI agents at scale.

## 1. Brand essence
The command centre for AI agent fleets. Dark-first — operators run long sessions. Every agent state must be readable at a glance. Slate Violet signals AI intelligence.

## 2. Color
Slate Violet `#6D5DF5` for primary actions, active agent ring, task progress bars. Dark canvas `#0D0F1A`. Agent active: green tint. Idle: amber tint. Error: red tint — never override.

## 3. Typography
Inter for labels. JetBrains Mono for agent IDs, task IDs, execution times, token counts, and error codes.

## 4. Space & layout
Dark system. Agent fleet: 3-up card grid. Task queue: 36px rows. Incident panel: slide-in right.

## 5. Components
**Agent card** — agent ID (mono) + name + model + status badge + tasks done (mono) + latency (mono).
**Task queue** — task ID (mono) + type + status + duration (mono) + priority badge.
**Approvals panel** — pending human-approval actions: agent + action + risk + approve/deny.
**Incident feed** — error + agent ID (mono) + timestamp (mono) + severity badge.

## 6. Motion
Hover 80ms. Modal 200ms. Tab switch 100ms fade. Status cross-fade 150ms.

## 7. Do / Don't
**Do:** Show agent state as text label + colour dot. Latency always in mono on every card.
**Don't:** Hiding error traces. Same visual treatment for active and idle states.

## 8. Voice & copy
Direct, professional, specific. Error messages name the problem and suggest the fix.

## 9. Accessibility
WCAG AA throughout. Keyboard navigable. Status always text label + color. Never color alone.
