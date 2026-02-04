## 2026-02-04 - Real-time Character Counter Initialization
**Learning:** When implementing a real-time character counter for a textarea, it's important to initialize the counter value on page load, not just on the 'input' event. This handles cases where the browser might restore previous input or when the field is pre-populated.
**Action:** Define an update function for the counter and call it both as an event listener and immediately after script execution.
