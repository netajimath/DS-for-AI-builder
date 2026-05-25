# Game HUD System Design System

> Category: healthcare-hud
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Game HUD System uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/game-hud-system-suite/`. It should be consumed together with the matching template pack.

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
name: Clinical Calm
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
  on-surface-variant: '#434655'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0053db'
  primary: '#004ac6'
  on-primary: '#ffffff'
  primary-container: '#2563eb'
  on-primary-container: '#eeefff'
  inverse-primary: '#b4c5ff'
  secondary: '#006a63'
  on-secondary: '#ffffff'
  secondary-container: '#99efe5'
  on-secondary-container: '#006f67'
  tertiary: '#005d73'
  on-tertiary: '#ffffff'
  tertiary-container: '#007793'
  on-tertiary-container: '#dcf4ff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b4c5ff'
  on-primary-fixed: '#00174b'
  on-primary-fixed-variant: '#003ea8'
  secondary-fixed: '#9cf2e8'
  secondary-fixed-dim: '#80d5cb'
  on-secondary-fixed: '#00201d'
  on-secondary-fixed-variant: '#00504a'
  tertiary-fixed: '#b7eaff'
  tertiary-fixed-dim: '#6cd3f7'
  on-tertiary-fixed: '#001f28'
  on-tertiary-fixed-variant: '#004e61'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  hero-title:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '750'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  hero-title-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '750'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: '1.3'
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '650'
    lineHeight: '1.4'
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.6'
  badge:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.01em
  label-caps:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '700'
    lineHeight: '1'
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style
The design system is a high-performance interface designed for the intersection of healthcare and real-time clinical management. It adopts a **Corporate / Modern** style with subtle **Glassmorphism** influences to bridge the gap between a high-utility gaming HUD and a mission-critical medical tool.

The brand personality is **Precise, Vital, and Serene**. It prioritizes cognitive ease for clinicians under high-pressure environments by utilizing ample whitespace, a structured information hierarchy, and a sophisticated color palette that evokes cleanliness and technological sophistication. The emotional response should be one of "Clinical Calm"—where the user feels in total control of complex data streams.

## Colors
The palette is rooted in "Clinical Blue" to establish immediate trust and authority. "Health Teal" and "Care Cyan" are used as functional accents to differentiate medical workflows, such as telemetry, prescriptions, or patient records.

- **Primary (Clinical Blue):** Used for primary actions, active states, and core branding elements.
- **Secondary (Health Teal):** Reserved for specialized clinical modules and successful status indicators.
- **Accent (Care Cyan):** Used for informational badges, highlight states, and secondary telemetry data.
- **Background (EHR Canvas):** A slightly cool-tinted off-white to reduce eye strain during long shifts.
- **Gradients:** Use the primary-to-secondary gradient sparingly for high-impact HUD elements, such as progress bars for critical tasks or premium dashboard headers.

## Typography
This design system utilizes **Inter** exclusively to maximize legibility and technical precision. The typographic scale is optimized for "glanceability"—the ability for a clinician to extract meaning from the UI in a fraction of a second.

**Usage Guidelines:**
- **Hero Title:** Reserved for main dashboard summaries or critical patient alerts.
- **Section Titles:** Use for modular HUD panels (e.g., "Vitals Monitoring", "Active Tasks").
- **Body:** Standardized for patient notes and clinical documentation.
- **Label Caps:** Used for metadata headers within cards to provide structure without adding visual noise.

## Layout & Spacing
The layout follows a **Fluid Grid** model based on a **4px base unit with an 8px rhythm**. This ensures components feel tight and professional, mirroring the density of a high-performance HUD.

- **Desktop:** 12-column grid with 24px gutters. Use flexible "Panels" that can be pinned or docked to the edges of the screen.
- **Tablet:** 8-column grid with 16px gutters. Optimized for touch-friendly targets and clinical cart displays.
- **Mobile:** 4-column grid with 16px margins. Focus on single-column stacks for rapid data entry.

Alignment should be strictly geometric. Avoid large, loose padding; favor compact, structured information modules.

## Elevation & Depth
Depth is created through **Tonal Layers** and **Ambient Shadows**. Surfaces should feel distinct but grounded.

- **Level 0 (Canvas):** `#F8FAFC` background.
- **Level 1 (Panels/Cards):** White background with a subtle `1px` stroke in `#E2E8F0` and a soft, low-opacity shadow (e.g., `0 4px 6px -1px rgba(0, 0, 0, 0.05)`).
- **Level 2 (Modals/Overlays):** White background with a more pronounced elevation shadow and a `backdrop-filter: blur(8px)` for the background overlay to maintain the HUD aesthetic.
- **Active HUD Elements:** Use "Care Cyan" or "Clinical Blue" outer glows (5px-10px blur) to indicate critical monitoring status or active selection.

## Shapes
The shape language is "Soft-Modern," balancing the sterility of medical environments with the approachability of modern software.

- **Containers & Cards:** Use the `16px` radius to create a friendly, premium feel.
- **Interactive Elements:** Buttons and inputs use slightly sharper `8px` and `10px` radii to signal "clickability" and precision.
- **Status Indicators:** Use `Pill` shapes (999px) for badges and chips to contrast against the rectangular grid of the dashboard.

## Components

### Buttons
- **Primary:** Gradient background (Clinical Blue to Health Teal), white text, 8px radius. High-impact shadow on hover.
- **Secondary:** White background, Clinical Blue border (1.5px), Blue text.
- **Ghost:** No border or background; uses Clinical Blue text. For low-priority utility actions.

### Input Fields
- **Standard:** 10px radius, `#F1F5F9` background, `#CBD5E1` border. On focus: border changes to Clinical Blue with a 2px soft glow.
- **Labels:** Use "Badge" typography style above the input, aligned left.

### Cards & HUD Modules
- **Clinical Card:** 16px radius, white surface, subtle 1px border.
- **Header:** Contains a 20px Icon (e.g., Heart pulse) + Section Title.
- **Body:** Data density should be high but organized with 8px vertical spacing.

### Badges & Chips
- **Status Pills:** Pill-shaped, low-opacity background (10%) of the status color (e.g., Red for Urgent, Teal for Stable) with high-contrast text. 

### Icons
- Use **Modern Rounded Line Icons** with a 2px stroke weight.
- Default color: `#64748B` (Neutral).
- Active color: `#2563EB` (Primary).
- Key icons: *Heart pulse (Vitals), Calendar (Schedule), Document (Records), Pill (Meds), Shield (Privacy), Message (Comms), Search, Filter, Bell (Alerts), User (Patient).*

### Specialized HUD Components
- **Telemetry Sparklines:** Small, simplified line charts used inside cards to show 24-hour trends for patient vitals.
- **Urgency Banner:** A full-width top-bar in "Clinical Blue" or "Health Teal" for system-wide announcements.
