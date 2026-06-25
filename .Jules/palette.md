## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches built with `<button>` elements that lacked proper WAI-ARIA `switch` roles and keyboard accessibility. Screen reader users would not know these elements are toggles or what their current state is, and keyboard users would not see a focus outline.
**Action:** When implementing custom toggle switches with `<button>`, always add `role="switch"`, `aria-checked={isToggled}`, `aria-labelledby="label-id"`, and `focus-visible:ring-2 focus-visible:outline-none` classes for complete accessibility.
