## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-15 - Custom Toggle Buttons Accessibility
**Learning:** Found several custom boolean toggle components built using div/button primitives lacking semantic roles and state management. Without `role="switch"` and `aria-checked`, screen readers only announce them as "buttons" without conveying their current state (on/off).
**Action:** When implementing custom toggle switches using Tailwind, always include `role="switch"`, dynamically update `aria-checked={isToggled}`, link to visible labels using `aria-labelledby`, and include focus utility classes (`focus-visible:ring-2 focus-visible:outline-none focus-visible:ring-[#4d59a3]`) to ensure keyboard users can navigate and interact with them clearly.
