## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-14 - Custom Toggle Buttons Accessibility
**Learning:** Found custom toggle elements built with `div` and `button` lacking screen reader contexts and keyboard accessibility. Screen readers would just announce them as "button" without stating their current state or label.
**Action:** When implementing custom toggle elements, assign an `id` to the visible label, and add `role="switch"`, `aria-checked`, `aria-labelledby`, and keyboard focus styles (e.g. `focus-visible:ring-2 focus-visible:outline-none`) to the interactive button.
