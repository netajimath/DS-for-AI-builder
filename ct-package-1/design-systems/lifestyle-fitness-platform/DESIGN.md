# Lifestyle Fitness Platform Design System

> Category: fitness
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Lifestyle Fitness Platform uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/lifestyle-fitness-platform-suite/`. It should be consumed together with the matching template pack.

## 3. Color System

The default palette is domain-recommended, but colors are never locked. Users may override primary/secondary brand colors through the flexible token layer.

## 4. Typography

Use a professional product UI rhythm: compact labels, readable body copy, and clear dashboard/page titles. Dense operational screens should favor scanability over decorative typography.

## 5. Spacing & Grid

Use responsive grids, dense-but-readable card spacing, and mobile transformations that convert wide tables or boards into stacked cards.

## 6. Layout & Composition

Each product screen should preserve its original screen intent: dashboard, workspace, detail view, mobile flow, review queue, or command center. Do not collapse every screen into the same generic shell.

## 7. Components

Core components are defined in `components.manifest.json` and visually referenced in `components.html`. Use source-screen-specific components where applicable.

## 8. Motion & Interaction

Use short view transitions, visible focus states, hover/active states for pointer devices, and reduced-motion fallbacks.

## 9. Accessibility Rules

All generated outputs must include visible focus, readable contrast, keyboard-operable controls, semantic regions, table/card alternatives for mobile, and safe states for destructive actions.

## 10. Anti-patterns

- Do not use the same layout for every screen.
- Do not replace product-specific components with generic metric cards.
- Do not remove domain objects from tables, workflows, or cards.
- Do not rely only on color to communicate status.

## 11. Prompt Guidance for Vibe Code

When this design system is selected, generate connected product screens using the template pack, sample data, and original source screen patterns.

---

## Source Design Direction

---
name: High-Performance Athlete System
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
  on-surface-variant: '#3e4a3d'
  inverse-surface: '#283044'
  inverse-on-surface: '#eef0ff'
  outline: '#6e7b6c'
  outline-variant: '#bdcaba'
  surface-tint: '#006e2d'
  primary: '#006b2c'
  on-primary: '#ffffff'
  primary-container: '#00873a'
  on-primary-container: '#f7fff2'
  inverse-primary: '#62df7d'
  secondary: '#0051d5'
  on-secondary: '#ffffff'
  secondary-container: '#316bf3'
  on-secondary-container: '#fefcff'
  tertiary: '#994100'
  on-tertiary: '#ffffff'
  tertiary-container: '#c05400'
  on-tertiary-container: '#fffbff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#7ffc97'
  primary-fixed-dim: '#62df7d'
  on-primary-fixed: '#002109'
  on-primary-fixed-variant: '#005320'
  secondary-fixed: '#dbe1ff'
  secondary-fixed-dim: '#b4c5ff'
  on-secondary-fixed: '#00174b'
  on-secondary-fixed-variant: '#003ea8'
  tertiary-fixed: '#ffdbca'
  tertiary-fixed-dim: '#ffb690'
  on-tertiary-fixed: '#341100'
  on-tertiary-fixed-variant: '#783200'
  background: '#faf8ff'
  on-background: '#131b2e'
  surface-variant: '#dae2fd'
typography:
  hero-title:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '750'
    lineHeight: 48px
    letterSpacing: -0.02em
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.01em
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '650'
    lineHeight: 30px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  hero-title-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '750'
    lineHeight: 40px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 8px
  sm: 16px
  md: 24px
  lg: 32px
  xl: 48px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style

The design system is engineered for a high-performance fitness platform that feels kinetic, precise, and premium. The brand personality is "The Professional Coach in Your Pocket"—authoritative yet motivating, focusing on clarity of data and the friction-less transition between physical exertion and digital tracking.

The visual style is **Corporate Modern with a High-Contrast Athletic edge**. It utilizes a "Lifestyle Canvas" background to maintain a clean, editorial look while using vibrant, saturated accents to signal energy and movement. The interface relies on crisp execution, generous whitespace to reduce cognitive load during workouts, and subtle depth to organize complex physiological data.

## Colors

The color strategy centers on "Energy Green" for success states and primary actions, symbolizing growth and vitality. "Fitness Blue" provides a grounded, professional counterpoint for secondary navigation and stability. 

- **Primary & Gradients:** Use the Energy Green to Fitness Blue gradient for high-impact moments like workout completion summaries, premium feature upsells, and primary CTA backgrounds.
- **Accent:** "Active Orange" is reserved for high-urgency notifications, calorie-burn metrics (Heat/Flame), and time-sensitive alerts.
- **Neutrals:** The "Lifestyle Canvas" background provides a soft, cool-toned base that prevents eye fatigue. Text hierarchy is strictly enforced through the contrast between deep Navy (#0F172A) and Slate (#475569).

## Typography

This design system uses **Inter** exclusively to lean into a systematic, utilitarian aesthetic that remains highly legible under various lighting conditions (e.g., outdoor running or dim gyms).

- **Weight Variance:** Use the unique 750 and 650 weights to create a distinct visual hierarchy that standard "Bold" and "SemiBold" cannot achieve.
- **Scale:** Hero titles should drop to `hero-title-mobile` (32px) on devices narrower than 600px to maintain balance.
- **Labels:** Small labels use uppercase with slight tracking to differentiate metadata from body prose.

## Layout & Spacing

The layout follows a **8px rhythmic grid** built on a 4px base. 

- **Grid System:** Use a 12-column fluid grid for desktop and a 4-column grid for mobile.
- **Touch Targets:** All interactive elements must maintain a minimum touch target of 44x44px, regardless of their visual size.
- **Container Strategy:** Content cards should use `sm` (16px) or `md` (24px) internal padding to ensure data density doesn't feel cluttered.
- **Reflow:** On mobile, side-by-side metric cards (e.g., Heart Rate and Pace) should stack vertically if the labels exceed 10 characters to prevent truncation.

## Elevation & Depth

Hierarchy is established through **Tonal Layers** and **Ambient Shadows**. 

- **Surface Tiers:** The base layer is the Lifestyle Canvas. Interactive cards sit one level above with a white (#FFFFFF) background. 
- **Shadow Profile:** Use extremely soft, low-opacity shadows (Color: #0F172A at 4% opacity) with a large blur radius (12px-24px) to create a "lifted" effect without heavy borders.
- **Active State:** When an element is pressed or "active," it should utilize a 2px inner stroke of the Primary color rather than increasing shadow depth, maintaining the "Fast" and "Practical" brand promise.

## Shapes

The shape language is "Soft-Geometric." 

- **Cards:** Use a generous 16px radius to make the UI feel approachable and modern.
- **Inputs:** A slightly tighter 10px radius differentiates data entry points from content containers.
- **Buttons:** Use a consistent 8px radius for a sharp, disciplined look.
- **Icons:** Icons must feature rounded terminals and a consistent 2px stroke width to match the typography's "Inter" terminal style.

## Components

### Buttons
- **Primary:** Energy Green background with White text. Height: 40px. 
- **Secondary:** Transparent background with 1px Fitness Blue border.
- **Ghost:** No background or border; used for "Cancel" or "Back" actions.

### Input Fields
- **Default:** 44px height, 10px radius. #F1F5F9 background with #475569 placeholder text.
- **Focus State:** 2px Energy Green border with a soft glow (4px blur).

### Cards
- **Workout Card:** 16px radius, white background, soft ambient shadow. Includes a 4px left-accent border in a color corresponding to the workout type (e.g., Orange for Cardio, Green for Strength).

### Progress Indicators
- **Activity Rings:** Use the Primary Gradient for the main progress ring. 
- **Chips:** Small, 12px-radius pills used for workout tags (e.g., "HIIT", "Yoga"). Backgrounds should be 10% opacity of the category color with 100% opacity text for accessibility.

### Icons
- Use modern line icons: Activity, Dumbbell, Heart, Flame, Apple, Medal, Search, Filter, Bell, User.
- Stroke: 2px consistent weight.
- Style: Slightly rounded corners (0.5px) on all stroke ends.
