# Integration Guide

## Loader order

1. Parse `manifest.json`.
2. Parse `product-packs/_registry.json`.
3. Parse `design-systems/_registry.json`.
4. Parse `design-templates/_registry.json`.
5. For a prompt, select a product pack first, then the suite template and design system.
6. Use suite `screens/` as source examples for connected app generation.
7. Use standalone templates when the user asks for a specific screen.

## Do not flatten product packs

A product pack is not one page. It includes multiple connected screens, sample data, previews, and a shared design system.

## Color system

Each design system uses tokenized colors. Brand/user overrides should be injected at token level, not by modifying raw styles.

## Validation

Run:

```bash
python3 validation/validate-master-package.py
```
