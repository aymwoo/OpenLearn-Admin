## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.
## 2024-05-17 - Icon-only buttons accessibility improvements
**Learning:** Some custom modal UI implementations lack essential screen-reader labeling on "close" buttons and don't provide adequate visual indication of keyboard focus.
**Action:** When working on modal or popover close actions, verify the presence of `aria-label`, ensure the embedded decorative icon has `aria-hidden="true"`, and enforce `focus-visible` utility classes for keyboard navigation.
