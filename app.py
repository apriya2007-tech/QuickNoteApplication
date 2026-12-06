from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "notes.db"


def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_db()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["GET"])
def get_notes():
    connection = get_db()
    notes = connection.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()
    connection.close()

    return jsonify([dict(note) for note in notes])


@app.route("/notes", methods=["POST"])
def save_note():
    data = request.get_json()
    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Please enter a note"}), 400

    connection = get_db()
    connection.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (content,)
    )
    connection.commit()
    connection.close()

    return jsonify({"message": "Note saved successfully!"})


if __name__ == "__main__":
    create_table()
    app.run(debug=True)