
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)

DATABASE = "books.db"


# Connect to database
def connect_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Initialize database and create books table
def init_db():
    conn = connect_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul VARCHAR(100) NOT NULL,
            penulis VARCHAR(100) NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Display all books
@app.route("/")
def index():
    conn = connect_db()

    books = conn.execute(
        "SELECT * FROM books ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template("index.html", books=books)


# Add a new book
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":

        judul = request.form["judul"]
        penulis = request.form["penulis"]

        conn = connect_db()

        conn.execute(
            "INSERT INTO books (judul, penulis) VALUES (?, ?)",
            (judul, penulis)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    return render_template("add.html")


# Edit an existing book
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = connect_db()

    book = conn.execute(
        "SELECT * FROM books WHERE id = ?",
        (id,)
    ).fetchone()

    if book is None:
        conn.close()
        abort(404)

    if request.method == "POST":

        judul = request.form["judul"]
        penulis = request.form["penulis"]

        conn.execute(
            "UPDATE books SET judul = ?, penulis = ? WHERE id = ?",
            (judul, penulis, id)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    conn.close()

    return render_template("edit.html", book=book)


# Delete a book
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    conn = connect_db()

    conn.execute(
        "DELETE FROM books WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# Run application
if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=6001, debug=True)
