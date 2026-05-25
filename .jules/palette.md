## 2024-05-18 - Accessibility Attributes on Custom Toggles
**Learning:** Custom toggle buttons (made with div/span and button elements) in this app required explicit `role="switch"`, `aria-checked`, `aria-labelledby`, and keyboard focus utility classes to be fully accessible and announce their state properly to screen readers.
**Action:** Always add `role="switch"`, `aria-checked`, linked `aria-labelledby`, and `focus-visible:ring-2` to custom toggle components across the application.
