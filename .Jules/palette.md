## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches lacking proper semantic roles, aria-checked states, and keyboard focus styling. Custom interactive elements built with `<div>` or `<button>` need explicit roles and state management for screen readers, and clear focus outlines for keyboard navigation.
**Action:** When implementing custom toggle buttons, ensure they include `role="switch"`, dynamically update `aria-checked`, link to visible labels using `aria-labelledby`, and include `focus-visible` utility classes (e.g., `focus-visible:ring-2 focus-visible:outline-none`) to maintain screen reader and keyboard accessibility.
