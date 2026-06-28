## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches (`<button>` elements styled as toggles) missing the `role="switch"` attribute, `aria-checked` states, and proper label association (`aria-labelledby`). Without these, screen readers announce them merely as buttons rather than toggles, and state changes aren't properly communicated. Keyboard focus styles were also missing.
**Action:** Always implement custom toggles with `role="switch"`, dynamic `aria-checked`, `aria-labelledby` referencing an `id` on the label text, and ensure keyboard accessibility with `focus-visible` styles.
