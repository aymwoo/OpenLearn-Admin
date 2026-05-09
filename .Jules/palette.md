## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-14 - Accessible Custom Toggle Buttons
**Learning:** Custom toggle switches built with generic HTML elements (like `<button>`) must be explicitly semantically described to screen readers. Relying solely on visual changes (like CSS classes) leaves visually impaired users without knowledge of the toggle's current state. Keyboard-only users also need clear visual indicators when these elements receive focus.
**Action:** Always implement custom toggles with `role="switch"`, dynamically update `aria-checked`, link them to visible labels using `aria-labelledby`, and ensure keyboard navigability with robust focus-visible styling (e.g., `focus-visible:ring-2 focus-visible:outline-none`).
