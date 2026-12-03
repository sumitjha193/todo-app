"""
Simple To-Do List web app
Built with Flask (web framework) and SQLite (a small database stored in one file).

Run it with:  python app.py
Then open:    http://127.0.0.1:5000
"""

import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DATABASE = "todo.db"  # the database file is created automatically


def get_db():
    """Open a connection to the database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # lets us use task["title"] instead of task[1]
    return conn


def create_table():
    """Create the tasks table the first time the app runs."""
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id    INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT    NOT NULL,
                done  INTEGER NOT NULL DEFAULT 0
            )
            """
        )


# ---------- Pages and actions ----------

@app.route("/")
def index():
    """Show all tasks."""
    with get_db() as conn:
        tasks = conn.execute("SELECT * FROM tasks ORDER BY done, id DESC").fetchall()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    """Add a new task from the form."""
    title = request.form.get("title", "").strip()
    if title:  # ignore empty input
        with get_db() as conn:
            conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    """Mark a task as done, or undo it."""
    with get_db() as conn:
        conn.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    """Delete a task."""
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return redirect(url_for("index"))


if __name__ == "__main__":
    create_table()
    app.run(debug=True)  # debug=True reloads the app when you save changes
