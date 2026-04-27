



























from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# Task list to match the PDF output
tasks = [
    {"text": "Install Python", "done": True},
    {"text": "Install Docker Desktop", "done": True},
    {"text": "Install Git", "done": True},
    {"text": "Create project folder", "done": True},
    {"text": "Create app.py", "done": True},
    {"text": "Create requirements.txt", "done": True},
    {"text": "Create Dockerfile", "done": True}
]

@app.route('/')
def index():
    template = """
    <div style="font-family: sans-serif; max-width: 600px; margin: auto; padding: 20px;">
        <header style="text-align: center; background: #f4f4f4; padding: 10px; border-radius: 10px;">
            <h2>Hello I'm Ahalya</h2>
            <p>Today Task - DevOps Tools - CI & Toolchain Fundamentals</p>
        </header>
        
        <h3>Manage Activities</h3>
        <form action="/add" method="POST">
            <input type="text" name="task" placeholder="Add new task..." required>
            <button type="submit">Add</button>
        </form>

        <h3>Today's Activity</h3>
        <ul style="list-style: none; padding: 0;">
            {% for task in tasks %}
                <li style="margin-bottom: 10px; display: flex; justify-content: space-between;">
                    <span>{{ loop.index }}: {{ task.text }}</span>
                    <button style="background: red; color: white; border: none; border-radius: 5px;">Delete</button>
                </li>
            {% endfor %}
        </ul>
    </div>
    """
    return render_template_string(template, tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task_text = request.form.get('task')
    if task_text:
        tasks.append({"text": task_text, "done": False})
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
