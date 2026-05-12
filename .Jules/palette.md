## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-12 - Accessible Custom Toggle Buttons
**Learning:** Custom toggle buttons implemented with generic `button` tags in React/Tailwind need explicit `role="switch"`, dynamic `aria-checked` bindings, and ID-based labeling (`aria-labelledby`) to convey state properly to screen readers. Relying solely on visual changes (colors/translation) is inaccessible.
**Action:** Whenever implementing a custom switch/toggle, ensure `role="switch"` is present, bind `aria-checked` to the state variable, and provide keyboard accessibility via `focus-visible` ring utilities.
