## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-14 - Custom Toggle Accessibility
**Learning:** Discovered custom toggle switches built with buttons that lacked `role="switch"`, `aria-checked` states, and logical labels (e.g., `aria-labelledby`). Without these, screen readers announce them as standard buttons, making their state (on/off) and purpose unclear. They also lacked `focus-visible` styling, hindering keyboard navigation.
**Action:** When implementing custom toggle switches, always add `role="switch"`, dynamically bind `aria-checked={isToggled}`, link the toggle to a text description using `aria-labelledby` or `aria-label`, and use `focus-visible:ring-2 focus-visible:outline-none` classes to ensure they are fully accessible to screen reader and keyboard users.
