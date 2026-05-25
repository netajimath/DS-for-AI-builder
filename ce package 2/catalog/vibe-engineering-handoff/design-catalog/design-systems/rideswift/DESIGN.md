# RideSwift

> **Category:** Mobility · On-demand
> **Tagline:** Your ride in seconds.

RideSwift connects riders with drivers instantly. The design language is
stark and confident: pure black backgrounds make the map the hero, Pacific
Cyan punctuates the actions that move people forward, and the whole chrome
recedes so the rider can focus on one thing — getting there.

## 1. Brand essence

RideSwift is about speed and certainty. Every interaction should feel
frictionless. The map IS the product; the UI is a layer on top that
appears when needed and vanishes when not. Black creates visual mass
and authority. Cyan is the only signal that something is ready, active,
or actionable.

## 2. Color

**Brand — Pacific Cyan `#1CA9C9`**
Used on: primary CTA ("Request RideSwift"), active driver marker,
ETA countdown ring, selected car type highlight. Max 2 uses per screen.
On the black background, cyan has natural brightness — never add glow.

**Black canvas `#000000`** — pure black. Not dark gray. Not navy. Black.
**Surface `#1A1A1A`** — cards, bottom sheets, map overlays.
**Sunken `#262626`** — secondary panels, driver details, fare breakdown.

**Surge pricing: `--surge-bg` `#FFB800`** — amber-gold on black.
Surge always shows in this amber. Never red (too alarming), never brand cyan.

## 3. Typography

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| ETA number | Inter | 700 | Large ETA countdown |
| Driver name | Inter | 600 | Primary card title |
| Body / labels | Inter | 400/500 | All UI chrome |
| Fare amounts | Inter | 600 + tabular-nums | All prices |
| License plate | Inter | 700 | ALL CAPS mono-spaced feel |

**Rules:**
- ETA headline: 48px, 700, white. Single most important number on screen.
- Fare amounts: tabular-nums, right-aligned, 600 weight.
- License plates: uppercase Inter 700, extra letter-spacing (0.1em).

## 4. Space & layout

- Mobile-primary: 390px viewport base.
- Bottom sheet: slides from bottom, 80px handle, fills 55–90% of screen.
- Map fills full viewport. UI overlays at top (search bar) and bottom (sheet).
- Driver card: 80px height, horizontal layout.

## 5. Components

**Request bar** — pill-shaped input, "Where to?" placeholder, black on
light map. On tap, expands to full-screen location search.

**Car selector** — horizontal scroll of ride types (Economy, Comfort,
Premium, XL). Active type: brand cyan border. Fare shown below each type.

**Driver card** — avatar (circular, 48px) + name + rating + car model +
plate (uppercase, spaced). ETA badge (cyan pill) top-right.

**Fare breakdown** — base fare + time + distance + surge multiplier
(amber if active) + fees + total. All right-aligned, tabular-nums.

**Surge indicator** — amber badge with lightning bolt + multiplier
(e.g. "1.8×"). Never red. Brief animation on first appearance.

**Trip status bar** — progress from "Finding driver" to "Arriving" to
"In trip" to "Arrived". Cyan fill progresses left to right.

## 6. Motion

- Request button: scale 1→0.97 on press (50ms), release back (150ms).
- Driver match: bottom sheet slides up 300ms, spring easing.
- Map recenter: 250ms, ease-in-out.
- ETA update: counter ticks down, no transition (real-time feeling).

## 7. Do / Don't

**Do:**
- Keep the map visible at all times — never full-screen UI blocking the map.
- Show ETA as the largest number on any active trip screen.
- Amber surge indicator: clear, calm, never alarming. "1.4× surge pricing."

**Don't:**
- Use red for surge — it creates anxiety. Use amber.
- Show fare breakdowns during the request flow — only after trip end.
- Animate the ETA counter — it should feel live, not computed.

## 8. Accessibility

- Black on cyan (`#000` on `#1CA9C9`) = 6.1:1 ✓
- ETA number needs `aria-live="polite"` for screen reader updates.
- Bottom sheet needs focus trap when open.

## 9. Voice & copy

Short. Confident. Present tense. "Finding your driver." Not "Please wait while we search."
Arrival: "Your driver is 2 min away." Not "Almost there!"
Surge: "Prices are slightly higher right now." Never "Demand is surging!"
