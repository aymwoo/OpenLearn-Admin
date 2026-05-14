## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.
## 2024-05-14 - Custom Toggle Button Accessibility
**Learning:** Discovered that custom toggle buttons (switch UI) built with standard `<button>` elements were completely opaque to screen readers (read as generic buttons without state) and lacked keyboard focus visibility.
**Action:** For all custom toggle switches, always include `role="switch"`, dynamically bind `aria-checked`, connect to their visual labels using `aria-labelledby` or `aria-label`, and add `focus-visible:ring-2 focus-visible:outline-none` classes for keyboard navigation.
