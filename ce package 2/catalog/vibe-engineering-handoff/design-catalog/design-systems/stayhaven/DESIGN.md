# StayHaven

> **Category:** Marketplace · Hospitality
> **Tagline:** Find your perfect stay, anywhere.

StayHaven connects guests with hosts who open their homes, unique properties,
and hidden spaces to travellers. The design language is warm, editorial, and
trust-forward — terracotta as the single accent, parchment canvas backgrounds,
and Playfair Display at headline scale to signal quality over hustle.

---

## 1. Brand essence

StayHaven is built on three ideas: **warmth** (a hearth, not a hotel),
**discovery** (places you won't find on a map), and **trust** (a real person
behind every listing). Every surface should feel hand-picked rather than
algorithmically ranked. Photography is the primary content; the UI recedes.

---

## 2. Color

**Accent — Terracotta `#C4633A`**  
A warm, earthy burnt orange. One visible use per screen: the primary CTA, the
save/heart button in its active state, or a single editorial accent stripe.
Never used as a background fill larger than a badge. Never in gradients.

**Canvas — Parchment `#FDFAF6`**  
The page background. Warmer than white, never cream or beige-heavy. Gives
photographs room to breathe.

**Surface — `#FFFFFF`**  
Cards, modals, drawers. Pure white so listing photos snap.

**Surface warm — Sand `#F4EDE4`**  
Table headers, image placeholder states, secondary panels. One step warmer
than surface.

**Ink — `#1A1410`**  
Primary text. Near-black with a warm undertone — never cold `#000`.

**Muted — `#6B5C52`**  
Host metadata, dates, amenity labels.

**Meta — `#9E8C84`**  
Captions, footnotes, disabled labels.

**Status palette:**  
- Available / confirmed: `#2E7D4F` green
- Pending / notice: `#B45309` amber
- Cancelled / error: `#C0392B` terracotta-red
- Informational: `#1E5F8E` ocean blue

---

## 3. Typography

| Role | Family | Weight | Size |
|------|--------|--------|------|
| Display / hero | Playfair Display | 700 | 48–72px |
| Heading L/M | Playfair Display | 600 | 28–40px |
| Heading S / title | Inter | 600 | 18–24px |
| Body / UI | Inter | 400/500 | 14–16px |
| Data / price / ID | Inter | 600 | 13–16px (tabular-nums) |
| Caption | Inter | 400 | 12px |

**Rules:**
- `--font-display` (Playfair Display) for hero titles, property names, and
  section headings only. Never below 18px.
- `--font-body` (Inter) for all UI chrome, amenity lists, and descriptions.
- Prices always use `font-variant-numeric: tabular-nums` with `--font-body`
  at weight 600. Do not use mono — StayHaven prices are lifestyle figures,
  not data columns.
- No ALL CAPS anywhere except very short filter chip labels (≤ 2 words).

---

## 4. Space & layout

- 4px base unit. Scale: 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96px.
- Listing grid: `repeat(auto-fill, minmax(280px, 1fr))`, 16px gap desktop,
  8px gap mobile.
- Map / list split: 55 / 45 at 1200px+; full-screen map at mobile.
- Card radius: 12px (`--radius-card`). Images inside cards: 12px top corners,
  0px bottom (flush with card edge).
- Modal radius: 20px (`--radius-overlay` extended — override in component).

---

## 5. Components

**Listing card** — image (aspect 4:3) + host badge (bottom-left) + save heart
(top-right). Below: property name (Playfair), location (muted), price/night
(tabular-nums), star/review count. NO border — the card floats on the parchment
canvas via subtle shadow only.

**Availability calendar** — 7-column grid. Available dates: white with hover
`--brand-subtle`. Booked: cross-hatched `--surface-warm`. Check-in/out
selection: `--brand` fill with white label.

**Price breakdown** — line-item table (base rate × nights, cleaning fee,
service fee, taxes) with a bold total at the bottom. All figures use
`font-variant-numeric: tabular-nums`. Never use mono — these are price
disclosures, not bank statements.

**Host profile** — circular avatar (56px), verified badge (terracotta star),
response rate + time, join date, superhost badge. Kept minimal; never larger
than the listing photos in visual weight.

**Review card** — reviewer name + avatar + date (muted) + star rating + body
text. Rating stars in `--warn` amber. No star imagery — use filled circles.

---

## 6. Motion

- Page transitions: fade-through, 180ms, `cubic-bezier(.2,0,0,1)`.
- Calendar date hover: 80ms background transition.
- Save heart: scale 1→1.2→1 on toggle, 200ms.
- Photo gallery: crossfade 220ms.
- No entrance animations on list cards (too many, causes cognitive overload).

---

## 7. Do / Don't

**Do:**
- Let listing photography dominate every screen. UI supports, never competes.
- Show host personality — name, photo, response rate — before amenities.
- Surface the total price (with fees) as early as possible. No surprise reveals.
- Use warm, inviting copy: "Your home for the weekend" not "Property ID 48291".

**Don't:**
- Use `--brand` as a fill on large surface areas — it overwhelms the warmth.
- Stack more than 2 CTAs at the same visual level.
- Show ratings without the review count — "5.0" means nothing alone.
- Use cold grays. Every neutral must have a warm undertone.

---

## 8. Voice & copy

Short. Warm. Human. Write as if a trusted friend is recommending the place.
- Property descriptions: active voice, sensory detail, 2–3 sentences max.
- CTAs: "Book your stay" not "Submit". "Save" not "Add to wishlist".
- Error messages: "Those dates aren't available — try the week before?" not
  "Date conflict: booking request rejected."

---

## 9. Accessibility

- Minimum 4.5:1 contrast for all body and UI text.
- The terracotta accent on white (`#C4633A` on `#FFFFFF`) = 4.8:1 ✓ (barely —
  never reduce opacity below 100%).
- Calendar must be keyboard-navigable with arrow keys.
- The save/heart button needs `aria-label="Save [property name]"`.
- Never rely on the terracotta alone to indicate state — pair with an icon or
  label change.
