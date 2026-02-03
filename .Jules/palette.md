## 2025-05-14 - Accessible Character Counter Pattern
**Learning:** For social media feeds with character limits, a character counter is a key "delight" feature. To make it accessible, use `aria-live="polite"` on the counter so screen readers announce changes, and `aria-describedby` on the textarea to link it to the counter.
**Action:** Always include these ARIA attributes when implementing character counters for limited text inputs.
