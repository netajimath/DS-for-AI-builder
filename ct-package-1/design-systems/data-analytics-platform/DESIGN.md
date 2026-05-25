# Data Analytics Platform Design System

---
name: Modern SaaS Workbench
colors:
  surface: '#fcf8ff'
  surface-dim: '#dcd8e5'
  surface-bright: '#fcf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f5f2ff'
  surface-container: '#f0ecf9'
  surface-container-high: '#eae6f4'
  surface-container-highest: '#e4e1ee'
  on-surface: '#1b1b24'
  on-surface-variant: '#464555'
  inverse-surface: '#302f39'
  inverse-on-surface: '#f3effc'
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
  tertiary: '#00524c'
  on-tertiary: '#ffffff'
  tertiary-container: '#006c64'
  on-tertiary-container: '#94eae0'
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
  tertiary-fixed: '#9cf2e8'
  tertiary-fixed-dim: '#80d5cb'
  on-tertiary-fixed: '#00201d'
  on-tertiary-fixed-variant: '#00504a'
  background: '#fcf8ff'
  on-background: '#1b1b24'
  surface-variant: '#e4e1ee'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 18px
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  mono-data:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '450'
    lineHeight: 20px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  rhythm: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
  container-max: 1440px
  gutter: 24px
  margin-mobile: 16px
---

## Brand & Style

The design system is engineered for high-performance Customer Success teams. The personality is **Modern, Trustworthy, and Fast**, prioritizing clarity and data density without sacrificing a premium aesthetic. 

The visual style is **Corporate / Modern** with a focus on functional elegance. It utilizes a "SaaS Canvas" approach: a clean, neutral background that allows vibrant semantic status indicators and primary actions to stand out. The interface relies on precise geometry, generous whitespace in headers, and high-density information architecture in the workspace to evoke a sense of professional mastery and reliability.

## Colors

The palette is built on a foundation of "SaaS Canvas" (#F8FAFC) to provide a low-strain environment for long-duration work.

- **Primary & Secondary:** Indigo and Blue are used for primary navigation and high-intent actions.
- **Accent:** Growth Teal is reserved for positive trends and expansion metrics.
- **Semantic System:** Crucial for Customer Success workflows. Use these strictly for status mapping (e.g., Health Scores, Task Status).
- **AI/Automation:** The Purple (#7C3AED) identifies automated insights and AI-generated summaries, distinguishing machine logic from human input.

## Typography

This design system uses **Inter** for all primary UI interactions, chosen for its exceptional legibility in dense SaaS environments. For technical identifiers (ID numbers, API keys) and tabular financial data, **IBM Plex Mono** is employed to ensure character distinctness and perfect vertical alignment in columns.

- **Headlines:** Use tight letter spacing for a modern, "tucked" look.
- **Body:** Standardized at 14px for the core application to maximize information density.
- **Mono:** Used sparingly for IDs and numeric metrics to provide a "technical" feel to the workbench.

## Layout & Spacing

The design system utilizes a **4px base grid with an 8px rhythmic scale**. 

### Grid Model
- **Desktop:** 12-column fluid grid. Max content width of 1440px for dashboard views. Sidebar is fixed at 280px.
- **Tablet:** 8-column grid with 24px margins.
- **Mobile:** 4-column grid with 16px margins.

### Spacing Philosophy
Consistent vertical rhythm is maintained by using 8px increments (8, 16, 24, 32). Small 4px increments are reserved for tight internal component spacing, such as icon-to-text relationships or label-to-input pairings.

## Elevation & Depth

Visual hierarchy is established through **Tonal Layers** and **Ambient Shadows**.

- **Level 0 (Canvas):** #F8FAFC. The base layer for the entire application.
- **Level 1 (Surface):** #FFFFFF. Used for cards and primary content containers. Features a 1px border (#CBD5E1) and a very soft, diffused shadow (0px 1px 3px rgba(15, 23, 42, 0.08)).
- **Level 2 (Popovers/Modals):** High-elevation surfaces. These use a more pronounced shadow (0px 10px 15px -3px rgba(15, 23, 42, 0.1)) to indicate focus and separation from the workbench.
- **Interactive States:** Buttons and clickable cards use a slight "lift" on hover (increased shadow) to provide tactile feedback.

## Shapes

The shape language is "Rounded" but controlled, providing a friendly yet professional appearance.

- **Small Components:** Buttons, badges, and chips use an 8px radius.
- **Inputs:** Form fields use a slightly more generous 10px radius to soften the data-entry experience.
- **Containers:** Dashboard cards and main content areas use a 16px radius to clearly define major sections of the UI.
- **System Icons:** Should follow a 2px stroke weight with slight corner rounding to match the UI.

## Components

### Buttons
- **Primary:** Solid Indigo (#4F46E5) with white text. 8px radius.
- **Secondary:** White background with Indigo border and text.
- **Ghost:** No border or background unless hovered. For low-priority actions.

### Input Fields
- **Default:** White background, 10px radius, #CBD5E1 border.
- **Focus State:** 2px ring of Secondary Blue (#2563EB) with an offset.
- **Validation:** Use Semantic colors (Blocked/Healthy) for real-time feedback.

### Cards
- **Workspace Cards:** 16px radius, #FFFFFF background, 1px border. 24px internal padding. 
- **Metric Cards:** Use "Mono-Data" typography for the primary number and Semantic colors for the trend indicator.

### Chips & Badges
- **Status Badges:** Subtle background tints of semantic colors (e.g., 10% opacity) with 100% opacity text for the "Healthy" or "Blocked" status.
- **Action Chips:** Neutral grey background, removable 'x' icon, used for filters.

### Lists & Tables
- **Data Tables:** Use IBM Plex Mono for all numeric columns. Rows should have a subtle hover state (#F1F5F9). Border-bottom only for row separation.

### AI Components
- Any AI-generated summary or recommendation must use the **AI/Automation** (#7C3AED) color for its border or a subtle gradient header to signal machine-originated content.