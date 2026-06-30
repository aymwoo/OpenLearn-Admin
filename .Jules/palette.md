## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-06-30 - Accessible Custom Toggles
**Learning:** Custom toggle buttons (made with div/span) are completely opaque to screen readers and difficult to use with keyboards unless semantic HTML and ARIA attributes are applied.
**Action:** When building custom toggle switches, always add `role="switch"`, dynamically set `aria-checked`, use `aria-labelledby` referencing a descriptive text ID, and ensure they have keyboard focus visible styling (`focus-visible:ring-2 focus-visible:outline-none`).
