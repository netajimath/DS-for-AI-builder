# Clinical EHR Usage

## Read Order
1. `DESIGN.md` — clinical safety philosophy, vital status conventions.
2. Paste `:root {}` from `tokens.css` as first `<style>`.
3. Patient MRN, drug doses, lab values, clinical dates/times → `--font-mono`.
4. Allergy alerts: always visible, `--allergy-bg` amber background.

## Design Highlights
Pine Teal `#2A6B5F` for navigation and primary actions only.
Vital signs: `--vital-normal` green / `--vital-abnormal` amber / `--vital-critical` red.
Allergy band: always present in patient header when allergies documented.
Lab values: right-aligned mono, H/L/C flag text alongside any color coding.

## Do
Show allergy alert band at top of every patient view — non-negotiable.
Reference range alongside every lab value: `4.5–11.0 ×10⁹/L`.
Drug doses always mono with unit: `500mg`, `0.9% NaCl 500mL`.

## Avoid
Animating vital signs or alert banners.
Using color alone for abnormal values — always pair with H/L/C flag.
Suppressing allergy warnings on any screen or workflow step.
