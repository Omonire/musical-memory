## 2024-07-26 - Adding placeholder text to Flask-WTF forms
**Learning:** A simple and effective way to improve form usability in Flask applications using Flask-WTF is to add placeholder text to input fields. This can be done directly in the form definition in `forms.py` without cluttering the HTML templates.
**Action:** To add any HTML attribute (like `placeholder`) to a WTForms field, use the `render_kw` argument. For example: `StringField('Username', render_kw={"placeholder": "Enter your username"})`. This is a reusable pattern for making forms more intuitive across the application.
