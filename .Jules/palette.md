## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-18 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches built with `<button>` tags that lacked semantic roles (`role="switch"`), state indicators (`aria-checked`), accessible names (`aria-labelledby`), and visible focus states for keyboard navigation. This prevents screen readers from understanding the control's purpose and state.
**Action:** When creating custom switch components from buttons, always include `role="switch"`, dynamically update `aria-checked`, link them to visible labels using `aria-labelledby`, add `aria-hidden="true"` to decorative inner elements, and implement focus styles (e.g., `focus-visible:ring-2 focus-visible:outline-none`).
