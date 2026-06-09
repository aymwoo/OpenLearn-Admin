## 2024-05-24 - Add accessible toggle buttons
**Learning:** Custom toggle buttons implemented with `div` or `button` elements need explicit `role="switch"` and dynamic `aria-checked` attributes to convey their state to screen readers, along with visible labels connected via `aria-labelledby` and standard `focus-visible` styling for keyboard users.
**Action:** Always ensure custom toggles are implemented as `<button role="switch">` with `aria-checked` and proper keyboard focus rings (`focus-visible:ring-2 focus-visible:outline-none`).
