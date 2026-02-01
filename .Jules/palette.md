## 2025-05-15 - [Consistent Feedback Patterns in Flask]
**Learning:** In Flask projects where templates are manually created (no base template), it's easy to omit essential feedback mechanisms like flash messages. This creates a "dead end" for users when actions fail (e.g., login).
**Action:** Always verify if `get_flashed_messages()` is implemented in all user-facing templates and ensure they use `role="alert"` for immediate screen reader feedback.
