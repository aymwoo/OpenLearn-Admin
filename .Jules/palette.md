## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2026-05-11 - Improve accessibility for custom toggles and icon-only buttons
**Learning:** Custom toggle buttons implemented with standard `<button>` and `<span>` elements lack implicit semantics for screen readers. Furthermore, icon-only buttons using generic elements or font icons (like material-symbols) often announce the underlying text visually, rather than what the action actually is, making them inaccessible.
**Action:** Always add `role="switch"` and dynamically manage `aria-checked` on custom toggle buttons. Additionally, link them to visible labels with `aria-labelledby` instead of nesting. For icon-only buttons, add a descriptive `aria-label` to the button itself, and hide the inner decorative icon with `aria-hidden="true"`. Apply `focus-visible` utility classes to both for proper keyboard navigation.
