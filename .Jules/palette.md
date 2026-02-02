## 2026-02-02 - [Playwright Label Ambiguity & Emoji Length]
**Learning:** When using Playwright's `get_by_label`, substring matches can cause ambiguity if one label contains another (e.g., 'Password' and 'Repeat Password'). Also, remember that JS `.length` counts UTF-16 code units, so emojis like 🎨 count as 2 characters.
**Action:** Use `exact=True` in `get_by_label` to avoid ambiguity. Factor in emoji length when setting test expectations for character counters.
