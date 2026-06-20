## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggles Accessibility
**Learning:** Found custom UI toggle buttons (created with standard button and span elements) lacking `role="switch"`, `aria-checked`, explicit label associations using `aria-labelledby`, and clear keyboard focus states. This makes it impossible for screen reader users to understand their function or state, and difficult for keyboard-only users to see when they have focus.
**Action:** When implementing custom toggle switches, always add `role="switch"`, dynamically update `aria-checked`, associate them with descriptive text using `aria-labelledby`, and ensure they have visible focus states (e.g., using Tailwind's `focus-visible:ring-2 focus-visible:outline-none focus-visible:ring-offset-2`).
