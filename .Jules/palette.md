## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.


## 2024-05-15 - Custom Toggle Buttons Accessibility
**Learning:** Found several custom built toggle buttons without proper ARIA roles (switch), checked states (aria-checked), and lacking explicit focus visible outlines (`focus-visible`). This makes it difficult for screen reader users to understand the state and function of the component.
**Action:** When creating or modifying custom toggles, always include `role="switch"`, dynamically update `aria-checked`, link to visible labels using `aria-labelledby`, add `aria-hidden="true"` on inner decorative elements, and include focus utility classes (e.g., `focus-visible:ring-2 focus-visible:outline-none focus-visible:ring-offset-1`) for complete accessibility.
