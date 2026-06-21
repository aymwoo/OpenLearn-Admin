## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches lacking proper ARIA roles and labels, which makes them inaccessible to screen readers. Relying solely on visual cues (like color changes) and mouse clicks excludes users who depend on assistive technologies.
**Action:** When implementing custom toggle switches, always add `role="switch"`, dynamically update `aria-checked`, link the toggle to a label using `aria-labelledby`, and ensure the element is focusable and styled for keyboard navigation using existing utility classes like `focus-visible:ring-2 focus-visible:outline-none focus-visible:ring-offset-2`.
