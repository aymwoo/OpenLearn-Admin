## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Switch Accessibility
**Learning:** Found custom UI toggle buttons built with `div`/`span` structures that lacked native toggle semantics. Without `role="switch"` and `aria-checked`, screen readers cannot announce the control's state or purpose, and without `focus-visible` classes, keyboard navigation users cannot see when the toggle has focus.
**Action:** When implementing custom toggle buttons, ensure they include `role="switch"`, dynamically update `aria-checked`, link to visible labels using `aria-labelledby`, and include `focus-visible` utility classes (e.g., `focus-visible:ring-2 focus-visible:outline-none`) to maintain screen reader and keyboard accessibility.
