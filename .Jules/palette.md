## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-18 - Making Custom Toggles Accessible
**Learning:** Custom toggle buttons (using div/span manipulation to look like a switch) are completely inaccessible to screen readers by default. They need explicit role definition, state representation, and text association to be understandable.
**Action:** Always add `role="switch"`, `aria-checked`, and `aria-labelledby` linking to the visible label, plus `aria-hidden="true"` on the purely decorative visual thumb piece. Ensure `focus-visible` classes are added for keyboard navigators.
