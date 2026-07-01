## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Switch Accessibility
**Learning:** Found multiple custom Tailwind toggle switches in settings lacking proper accessibility roles and states. Without `role="switch"` and dynamic `aria-checked` attributes, screen readers only announce them generically (e.g., as a button), leaving users unaware of the toggle's current state. Furthermore, the accompanying descriptive text was not programmatically linked via `aria-labelledby`.
**Action:** When implementing custom toggle switches, always use `role="switch"`, conditionally bind `aria-checked` to the state value, use `aria-labelledby` linking to the ID of its text label, and ensure robust keyboard focus (`focus-visible:ring-2`).
