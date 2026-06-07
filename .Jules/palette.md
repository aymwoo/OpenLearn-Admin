## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2026-06-07 - Modal Dialog Buttons Accessibility
**Learning:** Icon-only action buttons within modals (like the changelog close button) frequently miss accessibility metadata, making them invisible or confusing to screen readers and difficult to focus via keyboard navigation.
**Action:** Always add `aria-label`, `title`, `aria-hidden="true"` on the inner icon, and use `focus-visible:ring-2 focus-visible:outline-none focus-visible:ring-blue-500` (or primary color) on the button wrapper for modal actions.
