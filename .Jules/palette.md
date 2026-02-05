## 2026-02-05 - [Character Counter Pattern]
**Learning:** For textareas with character limits, a real-time character counter provides essential feedback. In this app, the post creation form uses plain HTML, so the counter must be implemented with manual ARIA attributes and inline JS.
**Action:** Use 'aria-describedby' on the textarea, 'aria-live="polite"' on the counter element, and initialize the count on both 'input' event and page load.
