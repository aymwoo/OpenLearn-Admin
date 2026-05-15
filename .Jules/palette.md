## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Buttons Accessibility
**Learning:** Found custom toggle buttons built with generic `<button>` elements in `settings` and `setup` pages that lack ARIA attributes (`role="switch"`, `aria-checked`), making it difficult for screen reader users to understand their state. They also lack visible focus outlines (`focus-visible`), hindering keyboard navigation.
**Action:** When implementing custom toggle/switch buttons, always include `role="switch"`, dynamically update `aria-checked`, link to a visible label using `aria-labelledby`, and add `focus-visible:ring-2 focus-visible:outline-none focus-visible:ring-offset-2` utility classes to maintain screen reader and keyboard accessibility.
