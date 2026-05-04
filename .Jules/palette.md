## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.
## 2026-05-04 - Custom Toggle Button Accessibility
**Learning:** Custom switch components built with `button` need explicit ARIA roles (`role="switch"`), state indicators (`aria-checked`), and explicit label mapping (`aria-labelledby`) to function properly for screen readers. They also need visible focus states for keyboard accessibility.
**Action:** Always add `role="switch"`, dynamic `aria-checked`, `aria-labelledby`, and `focus-visible:ring-2 focus-visible:outline-none focus-visible:ring-offset-2` utility classes to custom toggle buttons.
