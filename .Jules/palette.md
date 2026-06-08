## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Switch Accessibility
**Learning:** The settings page featured custom toggle buttons (divs styled as switches) that lacked necessary ARIA roles, states, and keyboard focus outlines. This made them invisible or confusing to screen readers and difficult to interact with via keyboard navigation.
**Action:** When implementing custom switch components, always include `role="switch"`, dynamically update `aria-checked`, link to a visible label using `aria-labelledby`, use `aria-hidden="true"` on purely visual internal elements, and apply `focus-visible` utility classes (e.g., `focus-visible:ring-2 focus-visible:ring-[#4d59a3] focus:outline-none`) to maintain screen reader and keyboard accessibility.
