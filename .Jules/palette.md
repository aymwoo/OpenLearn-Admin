## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2025-07-04 - Modal Close Buttons Accessibility
**Learning:** Found that the changelog modal close button was missing an ARIA label (`aria-label`), `aria-hidden="true"` on the inner material symbol icon, and visible focus states for keyboard navigation (`focus:outline-none focus-visible:ring-2 focus-visible:ring-primary`).
**Action:** Always verify that icon-only modal close buttons provide a screen-reader friendly `aria-label`, hide decorative inner icons via `aria-hidden="true"`, and include explicit focus ring styles to support keyboard accessibility.
