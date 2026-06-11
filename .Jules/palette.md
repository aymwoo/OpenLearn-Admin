## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-06-11 - Custom Toggle Switch Accessibility
**Learning:** Found custom toggle switches (`forcePush`, `backupBeforePull`, `autoRestoreWebConfig`) built with `button` elements that lacked accessibility semantics. They were missing `role="switch"`, `aria-checked` states, and connections to their labels (`aria-labelledby`). Additionally, they lacked keyboard focus styling.
**Action:** When creating custom toggle switches from `button` elements, always include `role="switch"`, dynamically update `aria-checked` based on the active state, use `aria-labelledby` to associate the switch with its visible label, and apply keyboard focus styles (e.g., `focus-visible:ring-2 focus-visible:outline-none`).
