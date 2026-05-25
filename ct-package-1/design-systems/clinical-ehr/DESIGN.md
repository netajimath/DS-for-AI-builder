# Clinical EHR Design System

> Category: healthcare
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Clinical EHR uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/clinical-ehr-suite/`. It should be consumed together with the matching template pack.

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
name: Clinical Precision Design System
colors:
  surface: '#faf8ff'
  surface-dim: '#d9d9e5'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3fe'
  surface-container: '#ededf9'
  surface-container-high: '#e7e7f3'
  surface-container-highest: '#e1e2ed'
  on-surface: '#191b23'
  on-surface-variant: '#434655'
  inverse-surface: '#2e3039'
  inverse-on-surface: '#f0f0fb'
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
  tertiary: '#943700'
  on-tertiary: '#ffffff'
  tertiary-container: '#bc4800'
  on-tertiary-container: '#ffede6'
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
  tertiary-fixed: '#ffdbcd'
  tertiary-fixed-dim: '#ffb596'
  on-tertiary-fixed: '#360f00'
  on-tertiary-fixed-variant: '#7d2d00'
  background: '#faf8ff'
  on-background: '#191b23'
  surface-variant: '#e1e2ed'
typography:
  display-patient-name:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.02em
  headline-section:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
  body-clinical-note:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  data-tabular:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 18px
  label-caps:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '700'
    lineHeight: 16px
    letterSpacing: 0.05em
  caption-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 24px
  density-compact: 8px
  density-comfortable: 16px
---

## Brand & Style
The design system is engineered for high-stakes clinical environments where cognitive load reduction and data integrity are paramount. The brand personality is **clinical, calm, and trustworthy**, designed to support healthcare providers during long shifts by minimizing visual noise and prioritizing patient safety.

The aesthetic follows a **Corporate Modern** approach with a focus on high-density information architecture. It leverages a "Clinical Canvas" philosophy: a muted, low-contrast background that allows critical medical alerts and patient data to command immediate attention. The interface evokes a sense of sterile precision, utilizing a structured grid and subtle elevation to organize complex medical histories, SOAP notes, and longitudinal data.

## Colors
The palette is rooted in medical authority and physiological clarity. 
- **Primary (Clinical Blue):** Reserved for primary navigation, active patient selection, and primary calls to action (e.g., "Sign Note").
- **Secondary (Health Teal):** Used for confirmed states, validated orders, and stable clinical metrics.
- **Canvas & Surface:** A layered approach using #F8FAFC for the application frame and pure #FFFFFF for patient charts and workspace cards to maximize legibility.
- **Semantic Logic:** 
    - **Critical Red (#DC2626):** For allergies, "Panic" lab values, and high-risk contraindications.
    - **Amber Warning (#D97706):** For abnormal but non-critical labs and pending results.
    - **Safe Green (#16A34A):** For normal vitals and successful medication administration.
- **Data Visualization:** Trend lines use varying weights of Neutral Gray (#64748B) for historical data and Primary Blue for current trajectories.

## Typography
Inter is the exclusive typeface for this design system, chosen for its exceptional legibility in small sizes and high-density tables. 

**Usage Guidelines:**
- **Hierarchy:** Use `display-patient-name` for the patient header. `headline-section` identifies clinical modules (e.g., Labs, Medications).
- **Readability:** Clinical notes use a 14px base to balance information density with long-form reading comfort. 
- **Data Density:** For lab tables and flowsheets, use `data-tabular` at 13px. The medium weight (500) ensures numbers remain distinct against grid lines.
- **Labels:** Metadata (e.g., "Last Updated", "Ordering Provider") should use `label-caps` to differentiate purely informative text from actionable patient data.

## Layout & Spacing
The layout employs a **12-column fluid grid** for the main workspace, with a fixed-width (280px) left navigation for rapid context switching between patient lists and hospital departments.

**Clinical Density Modes:**
- **Standard:** 16px padding for general documentation and patient summaries.
- **Compact:** 8px padding for intensive care flowsheets and lab grids where seeing the maximum amount of data without scrolling is vital.

**Breakpoints:**
- **Mobile (<768px):** Single column. Sidebars collapse into a bottom drawer for "on-the-go" vitals entry.
- **Tablet (768px - 1280px):** 2-column layout. Left column for patient summary, right for active documentation.
- **Desktop (>1280px):** 3-column "Commander" view. Left: Chart Tree; Center: Active Note/Order; Right: Clinical Decision Support & Real-time Labs.

## Elevation & Depth
The design system utilizes **Tonal Layers** rather than heavy shadows to maintain a clean, sterile feel. 

- **Level 0 (Canvas):** #F8FAFC. The base of the application.
- **Level 1 (Clinical Cards):** Pure White with a 1px border (#E2E8F0) and a very soft, high-diffusion shadow (Y: 2px, Blur: 4px, Opacity: 4%). This is used for lab modules and medication lists.
- **Level 2 (Active Context):** Used for modals or fly-out menus (e.g., drug-drug interaction alerts). This uses a slightly deeper shadow (Y: 4px, Blur: 12px, Opacity: 8%) to focus the clinician's attention.
- **Overlays:** Critical alerts utilize a semi-transparent backdrop blur (8px) to obscure background noise and force immediate acknowledgement of safety warnings.

## Shapes
Shapes are structured to feel professional and reliable. A **Soft (0.25rem / 4px - 6px)** radius is the standard for most UI components, including input fields and cards. This provides a modern touch without appearing overly "casual" or "playful."

- **Standard Elements:** 6px radius for buttons, text inputs, and data cards.
- **Container Elements:** 8px radius for large workspace sections.
- **Status Pills:** Fully rounded (pill-shaped) to distinguish them from actionable buttons, making them instantly recognizable as "status-only" indicators.

## Components
- **Buttons:** Primary buttons use Clinical Blue with 6px rounding. Destructive actions (e.g., "Discontinue Med") use an outlined red style to prevent accidental clicks.
- **Clinical Chips:** Used for Allergies and Problem Lists. High-risk allergies must use a red background with white text; mild sensitivities use a light amber background.
- **Data Tables:** Zebra-striping is forbidden. Use thin #F1F5F9 horizontal borders only to maintain vertical scanning speed. Highlight "Abnormal" rows with a subtle #FFF7ED background tint.
- **Input Fields:** Use 1px borders (#CBD5E1) that thicken and change to Primary Blue on focus. Error states for incorrect dosage ranges must highlight the border in Critical Red.
- **Clinical Alerts (CDS):** Decision support cards should have a 4px left-accent border color-coded by severity (Red/Amber/Blue) to allow clinicians to scan importance without reading the full text.
- **Lists:** Patient lists should include a "high-priority" indicator (a 12px dot) for patients with unreviewed critical results.
