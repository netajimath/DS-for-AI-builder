# Drone Operations

> **Category:** Operations
> **Tagline:** Fly smart. Operate with precision.

## 1. Brand essence
Fleet operators manage missions, telemetry, and maintenance. Deep Teal signals operational precision.

## 2. Color
Deep Teal `#1D6B78` for active drone indicators, mission progress. Battery low: red.

## 3. Typography
Inter for labels. Mono for drone IDs, GPS coordinates, altitude, speed, battery %, mission IDs.

## 4. Space & layout
Map-primary 60/40 split. Fleet panel with status tiles.

## 5. Components
**Drone card** drone ID (mono) + status + battery % (mono, red when <20%) + altitude (mono).
**Mission status** mission ID (mono) + waypoints + ETA (mono) + progress bar.
**Telemetry** lat/lon (mono) + altitude (mono) + speed (mono) + battery (mono).

## 6. Motion
Hover 80ms. Modal 200ms. Tab switch 100ms fade. Status cross-fade 150ms.

## 7. Do / Don't
**Do:** Battery % in red when <20%. GPS full precision in mono always.
**Don't:** Rounding GPS coordinates. Hiding low-battery warnings.

## 8. Voice & copy
Direct, professional, specific. Error messages name the problem and suggest the fix.

## 9. Accessibility
WCAG AA throughout. Keyboard navigable. Status always text label + color. Never color alone.
