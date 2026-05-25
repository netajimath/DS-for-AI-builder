# Commerce Marketplace Design System

> Source-backed design system converted from `Commerce Marketplace.zip`.
> This design system supports a high-velocity multi-seller commerce experience across homepage, product listing, product detail, cart, checkout, and order tracking.

## 1. Visual Theme & Atmosphere

Commerce Marketplace uses a **high-velocity commerce** visual language: crisp, conversion-focused, trustworthy, and product-forward. It should feel like a modern marketplace that helps shoppers discover, compare, purchase, and track orders quickly.

## 2. Product Experience Principles

- Keep product content, price, rating, offer, delivery promise, and CTA visible without excessive navigation.
- Make search, filters, sorting, and category discovery fast and prominent.
- Preserve trust through seller ratings, return windows, delivery estimates, secure checkout cues, and payment clarity.
- Keep cart and checkout flows linear, reviewable, and recoverable.
- Use AI only where it improves discovery, bundling, recommendations, comparison, or delivery support.

## 3. Color System

Default palette: blue commerce trust + violet discovery + orange conversion accents.

The system is flexible:
- Domain default: blue / violet / orange
- User override: allowed
- Brand override: allowed
- Accessibility validation: required

Use blue for trust and primary navigation, orange for conversion CTAs and urgency, green for success/order shipped, red only for payment failures, inventory risk, or delivery exceptions.

## 4. Typography

Use `Plus Jakarta Sans` or equivalent for expressive headers, and `Inter` or system UI for interface text, pricing, and dense product metadata.

## 5. Spacing & Grid

Use a 12-column desktop grid, 8px spacing baseline, and card-based product display.

## 6. Components

Required components:
- Marketplace top navigation
- Search bar and category rail
- Product card
- Product listing grid
- Filter rail and sort control
- Product gallery
- Buy box
- Seller trust panel
- Rating and review summary
- Delivery promise card
- Cart line item
- Checkout stepper
- Payment method card
- Address card
- Order status timeline
- AI recommendation / bundle suggestion card

## 7. Motion and Interaction

- Product cards lift subtly on hover.
- Cart updates animate with a short confirmation.
- Checkout step transitions are calm and deterministic.
- Order tracking timeline uses progressive state movement.
- Respect reduced motion.

## 8. Accessibility Rules

- Primary CTA contrast must pass WCAG AA.
- Price, discount, stock, and delivery status must not rely on color alone.
- Checkout forms require visible labels, error states, keyboard focus, and review before submit.
- Product cards must have accessible names and meaningful image alt text.
- Mobile sticky checkout CTA must not hide critical information.

## 9. Anti-patterns

Avoid:
- Generic card/table dashboards for marketplace flows
- Hidden pricing or hidden delivery costs
- Color-only status
- Overusing promotional orange for every action
- AI recommendations without explanation or user control

## 10. Source Design Direction

```yaml
---
name: High-Velocity Commerce
colors:
  surface: '#faf8ff'
  surface-dim: '#d2d9f4'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f3ff'
  surface-container: '#eaedff'
  surface-container-high: '#e2e7ff'
  surface-container-highest: '#dae2fd'
  on-surface: '#131b2e'
  on-surface-variant: '#434655'
  inverse-surface: '#283044'
  inverse-on-surface: '#eef0ff'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0053db'
  primary: '#004ac6'
  on-primary: '#ffffff'
  primary-container: '#2563eb'
  on-primary-container: '#eeefff'
  inverse-primary: '#b4c5ff'
  secondary: '#712ae2'
  on-secondary: '#ffffff'
  secondary-container: '#8a4cfc'
  on-secondary-container: '#fffbff'
  tertiary: '#8e3c00'
  on-tertiary: '#ffffff'
  tertiary-container: '#b54e00'
  on-tertiary-container: '#ffece5'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b4c5ff'
  on-primary-fixed: '#00174b'
  on-primary-fixed-variant: '#003ea8'
  secondary-fixed: '#eaddff'
  secondary-fixed-dim: '#d2bbff'
  on-secondary-fixed: '#25005a'
  on-secondary-fixed-variant: '#5a00c6'
  tertiary-fixed: '#ffdbca'
  tertiary-fixed-dim: '#ffb690'
  on-tertiary-fixed: '#341100'
  on-tertiary-fixed-variant: '#783200'
  background: '#faf8ff'
  on-background: '#131b2e'
  surface-variant: '#dae2fd'
typography:
  hero-title:
    fontFamily: Plus Jakarta Sans
    fontSize: 40px
    fontWeight: '750'
    lineHeight: 48px
    letterSpacing: -0.02em
  hero-title-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '750'
    lineHeight: 38px
    letterSpacing: -0.02em
  page-title:
    fontFamily: Plus Jakarta Sans
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
  section-title:
    fontFamily: Plus Jakarta Sans
    fontSize: 22px
    fontWeight: '650'
    lineHeight: 30px
  product-title:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: '500'
    lineHeight: 22px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  code-sm:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  grid-max-width: 1440px
  gutter-desktop: 24px
  gutter-tablet: 20px
  margin-mobile: 16px
  stack-xs: 4px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 24px
  stack-xl: 40px
---

## Brand & Style
The design system is built to balance the energetic, fast-paced nature of a multi-seller marketplace with the rock-solid reliability required for high-value transactions. The aesthetic is **Corporate Modern** with a touch of **Minimalism**, prioritizing high-density information without visual clutter.

The target audience includes both tech-savvy consumers seeking a premium shopping experience and professional sellers who require clear, actionable data. The UI evokes a sense of efficiency, security, and quality through the use of expansive white space, precise typography, and a "content-first" hierarchy where product imagery is the hero.

## Colors
The palette is engineered for high conversion and psychological safety. 

- **Primary & Secondary:** "Marketplace Blue" and "Commerce Purple" are used for navigation and personalization cues, establishing a sophisticated tech-forward feel.
- **Action & Urgency:** "Commerce Orange" is reserved strictly for the final stages of the funnel (Add to Cart, Buy Now), while "Coral" is used for temporary marketing urgency like flash sales.
- **Trust Indicators:** "Trust Teal" is a specialized semantic color used for verification badges and secure checkout shielding to differentiate safety from standard "Success" states.
- **Surface Strategy:** Use "Commerce Canvas" for page backgrounds to allow "White" surface cards to pop with subtle depth.

## Typography
The typography system uses a tiered approach to differentiate brand moments from utility moments. 

**Plus Jakarta Sans** is used for headlines to provide a friendly, modern character that feels premium. **Inter** handles all functional body copy and product information for maximum legibility at small sizes. For technical identifiers—SKUs, Order IDs, and Tracking Numbers—**IBM Plex Mono** is employed to signal data accuracy and technical precision. 

Ensure that "Product Title" styles never exceed two lines of text; use ellipsis for overflow to maintain grid harmony.

## Layout & Spacing
This design system utilizes a **8px rhythmic grid** (with a 4px sub-step for tight components). 

- **Desktop (1280px+):** 12-column fluid grid. Use 24px gutters. Product listings should typically span 3 columns (4 items per row).
- **Tablet (768px - 1279px):** 8-column grid. Gutters shrink to 20px. 
- **Mobile (<767px):** 4-column grid with 16px side margins. Elements usually stack vertically, though product carousels may use horizontal overflow.

Spacing should be applied via a "stack" philosophy—consistent vertical margins between sections (stack-xl) and internal component elements (stack-sm).

## Elevation & Depth
Hierarchy is established using **Tonal Layers** supplemented by **Ambient Shadows**.

1.  **Level 0 (Canvas):** #F8FAFC. The lowest plane.
2.  **Level 1 (Surface):** #FFFFFF. Used for cards and sections. Features a subtle 1px border (#E2E8F0) and a soft, low-blur shadow (Y: 2px, Blur: 4px, 4% Opacity) to separate it from the canvas.
3.  **Level 2 (Interactive):** Hover states on product cards. The shadow intensifies (Y: 8px, Blur: 16px, 8% Opacity) to create a "lifting" effect.
4.  **Level 3 (Overlays):** Modals and dropdowns. These use a more aggressive shadow and a backdrop blur (8px) on the obscured layer to maintain focus.

Avoid heavy black shadows; instead, use shadows tinted with the Neutral #0F172A color at very low opacities.

## Shapes
The shape language is varied to signify the "container's" importance and content type. While the base roundedness is `2` (0.5rem), the system scales radius based on the size of the object:

- **Small Controls (Buttons/Chips):** 8px radius for a compact, efficient feel.
- **Input Fields:** 10px radius to provide a slightly softer, more inviting touch area.
- **Product Cards:** 16px radius. This larger curve frames product photography elegantly.
- **Promo Banners:** 24px radius. These are high-impact, editorial moments that should look distinct from the functional UI.

## Components

### Buttons
- **Primary:** Marketplace Blue background, white text. 40px height default.
- **Action (CTA):** Commerce Orange. Used exclusively for "Checkout" or "Buy Now."
- **Ghost:** Transparent background with a 1px border of the Primary color. Used for secondary actions like "View All."

### Product Cards
Cards are the core unit of the marketplace. They must include:
- A 1:1 aspect ratio image container.
- A 16px internal padding.
- Trust Teal badge for "Verified Sellers" in the top-right corner.
- Commerce Orange price text for high visibility.

### Inputs & Forms
- **Heights:** 44px for standard text inputs.
- **States:** Focus state uses a 2px Primary Blue ring with a 2px offset.
- **Labels:** Use "Label-Caps" typography (12px SemiBold) above the field for clear scanning.

### Chips & Badges
- **Status Badges:** Use Success Green (In Stock) or Critical Red (Out of Stock) with 10% opacity backgrounds and 100% opacity text.
- **Filter Chips:** 32px height, 8px radius. When active, use Primary Blue with white text.

### Trust Indicators
Consistent placement of "Trust Teal" elements (lock icons near credit card fields, checkmarks next to seller names) is mandatory to maintain the "Trustworthy" brand pillar.
```
