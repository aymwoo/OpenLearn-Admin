## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-07-02 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches lacking proper ARIA roles and labels, which makes them announce incorrectly or lack context for screen reader users, and also missing proper keyboard focus styles.
**Action:** When building custom toggle switches using buttons, ensure they have `role="switch"`, `aria-checked={boolean state}`, `aria-labelledby` linking to a descriptive label's `id`, and keyboard focus styling (e.g. `focus-visible:ring-2 focus-visible:outline-none focus-visible:ring-offset-2`).
