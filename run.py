from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# A simple in-memory list to store posts
posts = []

@app.route('/')
def index():
    return render_template('index.html', posts=posts)

@app.route('/add', methods=['POST'])
def add_post():
    content = request.form.get('content')
    if content:
        posts.append(content)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
