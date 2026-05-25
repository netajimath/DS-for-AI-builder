# OPS Control Factory

> **Category:** Manufacturing
> **Tagline:** Control the floor. Own the output.

## 1. Brand essence
Factory supervisors monitor production lines, machine states, quality control, and OEE.

## 2. Color
Slate Gray `#374151` for structural elements. Machine running: green. Idle: amber. Fault: red.

## 3. Typography
Inter. Mono for machine IDs, part numbers, production counts, OEE %, fault codes, cycle times.

## 4. Space & layout
Compact, data-dense. Production line: horizontal status strip. Machine grid: status tiles.

## 5. Components
**Machine tile** machine ID (mono) + name + status + OEE % (mono) + output (mono) + fault code (mono if fault).
**Production run** order ID (mono) + part number (mono) + target (mono) + actual (mono) + scrap % (mono).
**OEE dashboard** availability x performance x quality = OEE ring.

## 6. Motion
Hover 80ms. Modal 200ms. Tab switch 100ms fade. Status cross-fade 150ms.

## 7. Do / Don't
**Do:** OEE % as the primary KPI always prominent. Fault codes always in mono.
**Don't:** Color alone for machine status. Rounding production counts.

## 8. Voice & copy
Direct, professional, specific. Error messages name the problem and suggest the fix.

## 9. Accessibility
WCAG AA throughout. Keyboard navigable. Status always text label + color. Never color alone.
