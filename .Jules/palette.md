## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2026-05-03 - Custom Toggle Switches Accessibility
**Learning:** Custom UI toggle elements built with `<button>` and internal moving spans lacked proper semantics. Without `role="switch"`, `aria-checked`, and `aria-labelledby` linked to the visible text, screen reader users cannot perceive the element's purpose or state.
**Action:** When implementing custom toggle buttons, ensure they include `role="switch"`, dynamically update `aria-checked`, link to visible labels using `aria-labelledby` (with matching `id` on the text label), and include `focus-visible` utility classes to maintain screen reader and keyboard accessibility.
