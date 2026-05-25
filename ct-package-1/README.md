# Vibe Open Design Master Engineering Package

This package merges the validated Product Experience Pack batches into one Nexu/Open Design-compatible engineering handoff package.

## Current contents

- **Product experience packs:** 61
- **Design systems:** 61
- **Design templates total:** 351
- **Suite templates:** 61
- **Standalone screen templates:** 290
- **Screen HTML files:** 449

## Main folders

```text
vibe-open-design-master-engineering-package/
├── design-systems/
├── design-templates/
├── product-packs/
├── docs/
├── validation/
├── source-map/
├── gallery.html
└── manifest.json
```

## Integration entry points

1. Open `gallery.html` to visually browse packs.
2. Load `manifest.json` for package-level metadata.
3. Load `design-systems/_registry.json` for all visual/component systems.
4. Load `design-templates/_registry.json` for suites and standalone templates.
5. Load `product-packs/_registry.json` to map each product pack to its design system, suite template, screens, and previews.

## Important model

Each product pack has two layers:

```text
design-systems/<id>/
  DESIGN.md
  tokens.css
  components.html
  manifest.json
  components.manifest.json

design-templates/<id>-suite/
  SKILL.md
  example.html
  screens/
  previews/
  data/
```

Use the design-system layer for reusable design language and the template-suite layer for actual connected product experiences.


## V2 Update

Added Commerce Marketplace after cross-checking the user's local pack list.

Current counts:
- Product packs: 62
- Design systems: 62
- Templates: 358
- Suite templates: 62
- Standalone templates: 296
- Connected screens: 455

Ignored per instruction: Customer Success Workbench, Factory Operations, and missing #53.
