## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches lacking proper switch semantics and keyboard focus visibility. This makes it impossible for screen reader users to understand the current state or purpose of the toggle, and keyboard users cannot see when it is focused.
**Action:** When implementing custom toggle switches, always include `role="switch"`, dynamically update `aria-checked`, link to a visible label using `aria-labelledby` (or use `aria-label`), and include `focus-visible:ring-2 focus-visible:outline-none` for proper keyboard accessibility.
