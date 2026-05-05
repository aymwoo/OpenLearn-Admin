## 2024-05-14 - Header Action Buttons Accessibility
**Learning:** Found several icon-only header buttons lacking ARIA labels, missing `aria-hidden` on icons, and missing keyboard focus outlines (`focus-visible`). This makes it difficult for screen reader and keyboard-only users to understand or interact with the top bar utility actions.
**Action:** When adding utility or action icons, always include `aria-label`, add `aria-hidden="true"` to the icon itself, and use Tailwind's `focus-visible:ring-2 focus:outline-none` for proper keyboard accessibility.

## 2024-05-24 - Add ARIA Labels and Roles to Custom Toggle Buttons
**Learning:** Custom toggle buttons implemented with `div` or `span` elements disguised as buttons need semantic HTML elements and ARIA attributes for screen readers to recognize them properly. In this codebase, the standard toggle button design pattern involves a container div or span to provide the button label, and a custom built `<button>` to serve as the toggle. Screen readers fail to link the two without ARIA attributes.
**Action:** When implementing custom toggle buttons, ensure they include `role="switch"`, dynamically update `aria-checked`, link to visible labels using `aria-labelledby`, and include `focus-visible` utility classes (e.g., `focus-visible:ring-2 focus-visible:outline-none`) to maintain screen reader and keyboard accessibility.
