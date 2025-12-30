## 2024-07-25 - Improving Form UX in Flask-WTF

**Learning:** Adding placeholder text to form fields is a simple and effective way to improve usability. In this Flask project, which uses Flask-WTF, the most direct and safest way to do this is by using the `render_kw` argument on a form field definition. This avoids custom HTML and keeps the form logic centralized in `forms.py`.

**Action:** When I encounter other forms in this application, I will check if placeholder text could make them more intuitive. If so, I will apply this `render_kw={'placeholder': '...'}` pattern.
