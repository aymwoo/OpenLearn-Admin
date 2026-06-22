## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2026-06-22 - Custom Toggle Switch Accessibility
**Learning:** Custom UI toggle elements using generic `div` or `button` tags fail to communicate their state and purpose to screen readers without specific ARIA attributes.
**Action:** Always implement custom toggles with `role="switch"`, dynamic `aria-checked`, and a proper label using `aria-label` or `aria-labelledby` to ensure full accessibility.
