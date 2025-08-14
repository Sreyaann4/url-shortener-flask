from flask import Flask, request, render_template, redirect, url_for
import sqlite3
import string
import random
import os

app = Flask(__name__)

# ------------------- DATABASE SETUP -------------------
DB_FILE = "urls.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_url TEXT NOT NULL,
            short_code TEXT UNIQUE NOT NULL,
            clicks INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ------------------- HELPERS -------------------
def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

# ------------------- ROUTES -------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        original_url = request.form["url"]

        # Save to DB
        short_code = generate_short_code()
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("INSERT INTO urls (original_url, short_code) VALUES (?, ?)",
                  (original_url, short_code))
        conn.commit()
        conn.close()

        short_url = request.host_url + short_code
        return render_template("index.html", short_url=short_url)

    return render_template("index.html", short_url=None)

@app.route("/<short_code>")
def redirect_url(short_code):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT original_url, clicks FROM urls WHERE short_code=?", (short_code,))
    result = c.fetchone()

    if result:
        original_url, clicks = result
        c.execute("UPDATE urls SET clicks=? WHERE short_code=?", (clicks + 1, short_code))
        conn.commit()
        conn.close()
        return redirect(original_url)
    else:
        conn.close()
        return "URL not found", 404

@app.route("/stats")
def stats():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT original_url, short_code, clicks FROM urls")
    urls = c.fetchall()
    conn.close()
    return render_template("stats.html", urls=urls)

if __name__ == "__main__":
    app.run(debug=True, port=8000)
