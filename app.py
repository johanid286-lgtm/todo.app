from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'rahasia123'

# Inisialisasi database
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS todo (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    category TEXT NOT NULL
                )""")
    conn.commit()
    conn.close()


@app.route("/search")
def search_tasks():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    search_query = request.args.get("q", "")

    if search_query:
        tasks = conn.execute(
            "SELECT * FROM tasks WHERE user_id = ? AND task LIKE ?",
            (session["user_id"], f"%{search_query}%")
        ).fetchall()
    else:
        tasks = conn.execute(
            "SELECT * FROM tasks WHERE user_id = ?",
            (session["user_id"],)
        ).fetchall()
    conn.close()

    return render_template("index.html", tasks=tasks, search_query=search_query)
@app.route("/selesai/<int:task_id>")
def selesai_task(task_id):
    conn = get_db()
    conn.execute(
        "UPDATE tasks SET status='selesai' WHERE id = ?",
        (task_id,)
    )
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route("/")
def index():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT * FROM todo WHERE category='Pribadi'")
    pribadi = c.fetchall()
    c.execute("SELECT * FROM todo WHERE category='Umum'")
    umum = c.fetchall()
    conn.close()
    return render_template("index.html", pribadi=pribadi, umum=umum)

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title")
    category = request.form.get("category")
    if title and category:
        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("INSERT INTO todo (title, category) VALUES (?, ?)", (title, category))
        conn.commit()
        conn.close()
    return redirect(url_for("index"))

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    if request.method == "POST":
        title = request.form.get("title")
        category = request.form.get("category")
        c.execute("UPDATE todo SET title=?, category=? WHERE id=?", (title, category, id))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    else:
        c.execute("SELECT * FROM todo WHERE id=?", (id,))
        task = c.fetchone()
        conn.close()
        return render_template("edit.html", task=task)

@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("DELETE FROM todo WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/reset")
def reset():
    if os.path.exists("database.db"):
        os.remove("database.db")
    init_db()
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True,)
