# Clinical EHR

> **Category:** Healthcare · Clinical
> **Tagline:** Every patient. Every detail. Every time.

Electronic health record system for clinical staff. Pine Teal anchors the
system — calm and health-associated without the sterile coldness of pure blue.
The EHR must surface critical information instantly; information hierarchy
is a patient safety issue.

## 1. Brand essence
In clinical settings, the UI is a medical instrument. Clarity is patient
safety. Critical vitals must be visible at a glance. Abnormal values
must be unmissable. The brand teal recedes; status colors lead.

## 2. Color
**Pine Teal `#2A6B5F`** — active navigation, primary actions.
**Vital status:** normal `--vital-normal` green-tint bg. Abnormal `--vital-abnormal`
amber bg. Critical `--vital-critical` red-tint bg.
**Allergy alerts:** `--allergy-bg` amber-gold, always shown prominently.
**Medication safety:** red for contraindications, amber for interactions.
These medical conventions are never overridden.

## 3. Typography
Inter throughout. JetBrains Mono for: patient MRN, NHS/ID numbers, drug
doses and concentrations, lab reference ranges and values, dates/times in
clinical contexts. Lab values: tabular-nums, right-aligned.

## 4. Space & layout
Patient header: sticky 64px with MRN, DOB, allergy alerts, active alerts.
Main content: tabbed (Summary | Vitals | Medications | Labs | Notes | Orders).
Vitals chart: 6-column grid (BP, HR, RR, Temp, SpO2, Weight).
Medications: compact 36px rows.

## 5. Components
**Patient header** — MRN (mono) + name + DOB (mono) + age + ward + bed +
allergy band (amber if allergies present) + alert icons.
**Vital sign card** — value (large mono) + unit + trend arrow + reference range
+ background color based on status.
**Medication row** — drug name (bold) + dose (mono) + route + frequency +
prescriber + last given (mono) + status badge.
**Lab result row** — test name + value (mono, color if abnormal) + units +
reference range (mono) + flag (H/L/C) + collected date (mono).
**SOAP note** — subjective / objective / assessment / plan sections with
timestamp (mono) and author attribution.

## 6. Motion
No animation on vital signs — they must appear instant and reliable.
Alert banners: no transition. Tab switch: 100ms fade only.

## 7. Do / Don't
**Do:** Show allergy alerts above the fold on every patient view. Always.
Show the reference range alongside every lab value — context is safety.
**Don't:** Animate critical alerts. Suppress allergy banners on any screen.
Use color alone to indicate abnormal values — always show H/L/C flag text.

## 8. Voice & copy
Clinical, precise. "BP 148/92 — above reference range" not "Blood pressure high."
Medication: "Metformin 500mg BD PO" — standard clinical abbreviation.

## 9. Accessibility
All vital status must pair color with text label (Normal / Abnormal / Critical).
Patient ID must read as individual digits for screen readers.
High-contrast mode must preserve all clinical status indicators.
