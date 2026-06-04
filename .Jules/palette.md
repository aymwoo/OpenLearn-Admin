## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Buttons Accessibility
**Learning:** Found custom toggle buttons (`<button>` elements styled as switches) that lacked semantic meaning and state communication for assistive technologies, and lacked focus indicators for keyboard navigation.
**Action:** When implementing custom toggle components, always include `role="switch"`, dynamically update `aria-checked`, link to visible labels using `aria-labelledby` (via an `id` on the label text), and include `focus-visible` utility classes (e.g., `focus-visible:ring-2 focus-visible:outline-none`) to maintain screen reader and keyboard accessibility.
