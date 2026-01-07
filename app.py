from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "tasks.db"

# ---------------- DATABASE HELPERS ---------------- #

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Initialize DB once
init_db()

# ---------------- ROUTES ---------------- #

# HOME – show all tasks
@app.route("/")
def home():
    conn = get_db_connection()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)

# ADD TASK
@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    if task:
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO tasks (task) VALUES (?)",
            (task,)
        )
        conn.commit()
        conn.close()
    return redirect(url_for("home"))

# DELETE TASK
@app.route("/delete/<int:id>", methods=["POST"])
def delete_task(id):
    conn = get_db_connection()
    conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (id,)
    )
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

# EDIT TASK PAGE
@app.route("/edit/<int:id>")
def edit_task(id):
    conn = get_db_connection()
    task = conn.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (id,)
    ).fetchone()
    conn.close()
    return render_template("edit.html", task=task)

# UPDATE TASK
@app.route("/update/<int:id>", methods=["POST"])
def update_task(id):
    new_task = request.form.get("task")
    if new_task:
        conn = get_db_connection()
        conn.execute(
            "UPDATE tasks SET task = ? WHERE id = ?",
            (new_task, id)
        )
        conn.commit()
        conn.close()
    return redirect(url_for("home"))

# ---------------- RUN APP ---------------- #

if __name__ == "__main__":
    app.run()
