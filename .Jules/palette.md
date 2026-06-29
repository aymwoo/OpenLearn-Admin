## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.
## 2024-05-18 - Make custom toggle switches accessible
**Learning:** Custom UI switches built with generic `<button>` elements lack semantic meaning for screen readers. In Next.js/React applications, it's critical to add `role="switch"`, dynamic `aria-checked` state, and link them to text labels via `aria-labelledby`. Furthermore, keyboard focus needs explicit styling, such as Tailwind's `focus-visible:ring-2` utilities.
**Action:** Always apply `role="switch"`, `aria-checked`, `aria-labelledby` (pointing to the text span id), and `focus-visible` utility classes when implementing custom toggle switches using standard HTML elements.
