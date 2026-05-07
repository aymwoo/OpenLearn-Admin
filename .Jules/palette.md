## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-07 - Make custom toggle switches accessible
**Learning:** Custom toggle buttons implemented with `div` or generic `button` tags lack semantic meaning, screen reader compatibility, and keyboard navigation visibility, creating an exclusionary experience for users relying on assistive technologies or keyboards.
**Action:** When building custom toggle switches, always include `role="switch"`, dynamically update `aria-checked`, link the switch to a visible label using `aria-labelledby`, and provide visible keyboard focus indicators using utility classes like `focus-visible:ring-2 focus-visible:outline-none`.
