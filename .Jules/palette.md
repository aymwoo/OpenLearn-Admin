## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-14 - Custom Toggle Button Accessibility
**Learning:** Custom UI components like toggle buttons constructed with `<div>` and `<button>` tags often lack proper semantic meaning for screen readers. Users won't know it acts as a switch or its current toggled state without explicit ARIA attributes.
**Action:** Always add `role="switch"` and dynamically bind `aria-checked={state}` to custom toggle buttons. Associate visible text with the toggle using `id` and `aria-labelledby`, and ensure keyboard accessibility by appending `focus-visible:ring-2 focus-visible:outline-none`.
