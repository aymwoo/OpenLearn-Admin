## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2026-06-24 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches lacking proper ARIA roles and labels, making them inaccessible to screen readers. Relying solely on a descriptive span nearby is insufficient.
**Action:** When implementing custom toggle switches, always add `role="switch"`, an `aria-checked` attribute bound to the state, an `id` to the descriptive text, and link them using `aria-labelledby`. Additionally, ensure proper keyboard focus styling with `focus-visible`.
