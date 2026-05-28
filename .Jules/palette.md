## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Switch Accessibility
**Learning:** Found custom UI toggle switches in the settings page built with raw `<button>` and `<span>` elements lacking proper ARIA roles and keyboard focus styles. This creates a barrier for screen reader users who won't know the element acts as a switch or its current state, and keyboard users won't see when it's focused.
**Action:** When implementing custom toggle buttons, always include `role="switch"`, dynamically update `aria-checked`, link to visible labels using `aria-labelledby`, add `aria-hidden="true"` to inner decorative elements, and include utility classes (e.g., `focus-visible:ring-2 focus-visible:outline-none`) to maintain full screen reader and keyboard accessibility.
