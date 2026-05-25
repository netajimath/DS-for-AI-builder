# LMS Platform Design System

> Category: education  
> Source design direction: Learning Focus / Cognitive Flow

## 1. Visual Theme & Atmosphere

Learning management platform for learner dashboards, course catalog, lesson player, quiz center, and cohort/instructor administration.

The system should feel product-ready, domain-specific, accessible, and reusable inside Vibe Code. It must avoid generic card-only layouts and must provide enough component language for both desktop and mobile generation.

## 2. Color System

Uses a flexible domain-recommended palette through `--brand-primary`, `--brand-secondary`, `--user-brand-primary`, and `--user-brand-secondary`. The user or brand may override colors without changing component structure.

## 3. Typography

Use a clear enterprise/product typography stack with strong hierarchy: page title, section header, metric label, table row, metadata, and status label.

## 4. Spacing & Grid

Use a responsive shell with strong gutters, cards, dense but readable tables, and mobile card transformation.

## 5. Layout & Composition

The system must support product workspaces, detail pages, dashboards, queues, mobile views, and role-based pages.

## 6. Components

Required components include shell navigation, metric cards, domain records table, detail panels, status chips, timeline/progression, AI recommendation card, show_widget preview, and responsive card variants.

## 7. Motion & Interaction

Use short, purposeful transitions and include the view-transition contract. Every control must have hover, focus-visible, active, disabled, and loading states.

## 8. Voice & Brand

Tone should be direct, useful, and domain-specific. Avoid placeholder text like “record” when a domain object is known.

## 9. Accessibility Rules

Maintain visible focus, tokenized contrast, keyboard reachable actions, semantic headings, readable table/card transformations, and reduced motion support.

## 10. Anti-patterns

- Do not use the same generic shell for all products.
- Do not omit mobile behavior.
- Do not replace domain objects with generic “items”.
- Do not use color as the only state indicator.

## 11. Source Notes

## Source design direction: learning_focus/DESIGN.md

---
name: Learning Focus
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#464555'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#777587'
  outline-variant: '#c7c4d8'
  surface-tint: '#4d44e3'
  primary: '#3525cd'
  on-primary: '#ffffff'
  primary-container: '#4f46e5'
  on-primary-container: '#dad7ff'
  inverse-primary: '#c3c0ff'
  secondary: '#0051d5'
  on-secondary: '#ffffff'
  secondary-container: '#316bf3'
  on-secondary-container: '#fefcff'
  tertiary: '#005522'
  on-tertiary: '#ffffff'
  tertiary-container: '#00702f'
  on-tertiary-container: '#78f591'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e2dfff'
  primary-fixed-dim: '#c3c0ff'
  on-primary-fixed: '#0f0069'
  on-primary-fixed-variant: '#3323cc'
  secondary-fixed: '#dbe1ff'
  secondary-fixed-dim: '#b4c5ff'
  on-secondary-fixed: '#00174b'
  on-secondary-fixed-variant: '#003ea8'
  tertiary-fixed: '#7ffc97'
  tertiary-fixed-dim: '#62df7d'
  on-tertiary-fixed: '#002109'
  on-tertiary-fixed-variant: '#005320'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  headline-xl:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  headline-xl-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.3'
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: '1.2'
    letterSpacing: 0.01em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.2'
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 0.5rem
  sm: 1rem
  md: 1.5rem
  lg: 2.5rem
  xl: 4rem
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 48px
  max-width: 1280px
---

## Brand & Style

The design system is engineered for high-performance learning environments. It prioritizes cognitive ease and academic rigor while maintaining an encouraging, modern atmosphere. The "Learning Focus" aesthetic balances the structured reliability of a traditional institution with the dynamic flexibility of digital education.

The visual language follows a **Modern Corporate** style with refined technical touches. It utilizes generous whitespace to reduce cognitive load, ensuring that educational content remains the primary focus. High-quality typography and a disciplined color application create a premium experience that feels both authoritative and accessible to students and educators alike.

## Colors

The palette is anchored by **Learning Indigo**, a color that evokes depth and intelligence. **Academic Blue** serves as a secondary accent to guide the eye toward interactive elements and supplementary actions. **Progress Green** is used strictly for success states, such as course completion and correct quiz answers.

To ensure WCAG AA compliance, text colors are strictly managed against the neutral background (#F8FAFC). Surface colors use subtle shifts in grey (Slate-50 to Slate-200) to define boundaries without the use of harsh lines. Gradients are reserved for high-impact areas like hero headers and milestone cards to provide a sense of premium "glow" and momentum.

## Typography

This design system utilizes **Inter** exclusively to maintain a systematic and utilitarian feel. The typeface’s high x-height and neutral character make it ideal for long-form reading in course modules. 

Typography is organized into a clear hierarchy to help students scan content effectively. Headlines use tighter letter spacing and heavier weights to command attention, while body text uses a generous 1.6 line-height to maximize legibility. For mobile devices, large headlines scale down to prevent excessive word wrapping while maintaining their relative visual weight.

## Layout & Spacing

The layout follows a **Fluid Grid** model with a maximum container width of 1280px to prevent line lengths from becoming too long for comfortable reading. A 12-column system is used for desktop, collapsing to 4 columns on mobile.

Spacing is built on a 4px baseline grid to ensure mathematical harmony. T

## Source design direction: cognitive_flow/DESIGN.md

---
name: Cognitive Flow
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#464555'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#777587'
  outline-variant: '#c7c4d8'
  surface-tint: '#4d44e3'
  primary: '#3525cd'
  on-primary: '#ffffff'
  primary-container: '#4f46e5'
  on-primary-container: '#dad7ff'
  inverse-primary: '#c3c0ff'
  secondary: '#0051d5'
  on-secondary: '#ffffff'
  secondary-container: '#316bf3'
  on-secondary-container: '#fefcff'
  tertiary: '#005522'
  on-tertiary: '#ffffff'
  tertiary-container: '#00702f'
  on-tertiary-container: '#78f591'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e2dfff'
  primary-fixed-dim: '#c3c0ff'
  on-primary-fixed: '#0f0069'
  on-primary-fixed-variant: '#3323cc'
  secondary-fixed: '#dbe1ff'
  secondary-fixed-dim: '#b4c5ff'
  on-secondary-fixed: '#00174b'
  on-secondary-fixed-variant: '#003ea8'
  tertiary-fixed: '#7ffc97'
  tertiary-fixed-dim: '#62df7d'
  on-tertiary-fixed: '#002109'
  on-tertiary-fixed-variant: '#005320'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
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
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-max: 1280px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
  stack-xs: 4px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 32px
  stack-xl: 64px
---

## Brand & Style
The design system is engineered for high-performance learning environments, prioritizing focus, clarity, and incremental progress. It targets professional learners and academic institutions who value a premium, distraction-free interface that feels both authoritative and encouraging.

The style is **Modern Corporate**, utilizing a refined "Learning Canvas" approach. It features high-quality whitespace, crisp typography, and subtle functional gradients. The aesthetic avoids unnecessary decoration in favor of "Progress-Oriented" visuals—where color and motion are used primarily to signal achievement and navigational flow. The interface should feel like a sophisticated physical workspace: organized, well-lit, and ready for deep work.

## Colors
The palette is rooted in "Learning Indigo" to establish trust and depth. The "Academic Blue" acts as a secondary driver for interactive elements, while "Progress Green" is reserved strictly for success states and completion metrics.

- **Primary & Secondary:** Used for branding, active navigation states, and primary actions. Use the primary-to-secondary gradient for high-impact moments like course certifications or "Start Lesson" buttons.
- **Surface Strategy:** Use the "Learning Canvas" (#F8FAFC) for global backgrounds to reduce eye strain. Use pure White (#FFFFFF) for content cards to create clear separation.
- **Deep Study Navy:** Specifically reserved for immersive modes, such as the video player or focus-reading sidebars, to minimize peripheral distraction.
- **Semantic States:** Warning Orange and Critical Red must be used sparingly to ensure they command immediate attention without causing user fatigue.

## Typography
Inter is used across all levels to maintain a systematic, utilitarian feel that ensures high legibility during long study sessions.

- **Hierarchy:** Use `display-lg` for dashboard welcomes and course titles. Use `headline-md` for module headers.
- **Body Text:** Use `body-lg` for lesson content to improve readability. `body-md` is the default for descriptions and UI labels.
- **Labels:** `label-md` uses uppercase tracking for category tags (e.g., "QUIZ", "RESOURCES") to distinguish them from actionable text.
- **Readability:** Maintain a maximum line length of 70 characters for 
