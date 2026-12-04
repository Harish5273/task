import os
import psycopg
from psycopg.rows import dict_row
from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/taskmanager"
)

def get_db():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)

def initialize_database():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id SERIAL PRIMARY KEY,
                title VARCHAR(200) NOT NULL,
                description TEXT,
                status VARCHAR(30) NOT NULL DEFAULT 'Pending'
            )
        """)

@app.route("/")
@app.route("/tasks")
def index():
    with get_db() as conn:
        tasks = conn.execute(
            "SELECT * FROM tasks ORDER BY id DESC"
        ).fetchall()
    return render_template("index.html", tasks=tasks)

@app.route("/tasks/new", methods=["GET", "POST"])
def new_task():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        status = request.form.get("status", "Pending")
        if not title:
            abort(400, "Task title is required")
        if status not in ("Pending", "In Progress", "Completed"):
            abort(400, "Invalid task status")
        with get_db() as conn:
            conn.execute("""
                INSERT INTO tasks (title, description, status)
                VALUES (%s, %s, %s)
            """, (title, description, status))
        return redirect(url_for("index"))
    return render_template("task_form.html", task=None)

@app.route("/tasks/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    with get_db() as conn:
        task = conn.execute(
            "SELECT * FROM tasks WHERE id = %s", (task_id,)
        ).fetchone()
        if task is None:
            abort(404)
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            status = request.form.get("status", "Pending")
            if not title:
                abort(400, "Task title is required")
            if status not in ("Pending", "In Progress", "Completed"):
                abort(400, "Invalid task status")
            conn.execute("""
                UPDATE tasks
                SET title = %s, description = %s, status = %s
                WHERE id = %s
            """, (title, description, status, task_id))
            return redirect(url_for("index"))
    return render_template("task_form.html", task=task)

@app.route("/tasks/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    return redirect(url_for("index"))


@app.route("/health")
def health():
    try:
        with get_db() as conn:
            conn.execute("SELECT 1")
        return {"status": "healthy"}, 200
    except Exception:
        return {"status": "unhealthy"}, 503

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000, debug=False)
