## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Buttons Accessibility
**Learning:** Found custom toggle buttons implemented using `div` or `button` elements that act as switches, but lacking semantic HTML roles and dynamic accessibility states. This hides the interactive state from screen reader users.
**Action:** When implementing custom toggle switches, always include `role="switch"`, dynamically update `aria-checked` to reflect the boolean state, link the toggle to a visible label using `aria-labelledby`, and optionally provide more context using `aria-describedby`. Ensure to add `focus-visible` utility classes (e.g., `focus-visible:ring-2 focus-visible:outline-none`) to maintain screen reader and keyboard accessibility.
