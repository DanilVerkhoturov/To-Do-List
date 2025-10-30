from flask import Flask, render_template, request, redirect, url_for
from database import init_db, add_task, get_tasks, delete_task

app = Flask(__name__)

# Инициализация базы данных
init_db()

@app.route('/')
def index():
    tasks = get_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task_content = request.form['content']
    if task_content:
        add_task(task_content)
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete(task_id):
    delete_task(task_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)