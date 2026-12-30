
import os
import sqlite3
import hashlib
from flask import Flask, request, render_template_string

app = Flask(__name__)

DB_PATH = os.getenv("DB_PATH", "/data/love_calculator.db")

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Love Calculator ❤️</title>
    <style>
        * { box-sizing: border-box; }
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #ff758c, #ff7eb3);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
            padding: 20px;
        }
        .container {
            background: white;
            padding: 35px;
            border-radius: 20px;
            width: 100%;
            max-width: 430px;
            text-align: center;
            box-shadow: 0 10px 35px rgba(0,0,0,.15);
        }
        h1 { color: #e84370; }
        input {
            width: 100%;
            padding: 14px;
            margin: 10px 0;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
        }
        button {
            width: 100%;
            padding: 14px;
            background: #e84370;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
        }
        button:hover { background: #c92d5a; }
        .result {
            margin-top: 20px;
            padding: 15px;
            background: #fff0f4;
            border-radius: 10px;
            color: #c92d5a;
        }
        .history {
            text-align: left;
            margin-top: 25px;
            font-size: 13px;
        }
        .history li { margin-bottom: 8px; }
    </style>
</head>
<body>
<div class="container">
    <h1>❤️ Love Calculator</h1>
    <p>Discover your love compatibility!</p>

    <form method="POST">
        <input name="name1" placeholder="Your name" required maxlength="80">
        <input name="name2" placeholder="Your partner's name" required maxlength="80">
        <button type="submit">Calculate Love ❤️</button>
    </form>

    {% if result is not none %}
    <div class="result">
        <h2>{{ name1 }} ❤️ {{ name2 }}</h2>
        <h1>{{ result }}%</h1>
        <p>{{ message }}</p>
    </div>
    {% endif %}

    <div class="history">
        <h3>Recent Calculations</h3>
        {% if history %}
        <ul>
        {% for item in history %}
            <li>{{ item[0] }} + {{ item[1] }} = {{ item[2] }}%</li>
        {% endfor %}
        </ul>
        {% else %}
        <p>No calculations yet.</p>
        {% endif %}
    </div>
</div>
</body>
</html>
"""

def init_db():
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calculations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name1 TEXT NOT NULL,
                name2 TEXT NOT NULL,
                percentage INTEGER NOT NULL
            )
        """)

def calculate_love(name1, name2):
    # Consistent results for the same pair of names.
    pair = sorted([name1.strip().casefold(), name2.strip().casefold()])
    value = "|".join(pair)
    digest = hashlib.sha256(value.encode()).hexdigest()
    return int(digest[:8], 16) % 101

def get_message(score):
    if score >= 80:
        return "Amazing connection! A beautiful match! 💕"
    elif score >= 60:
        return "There is a lovely connection! ❤️"
    elif score >= 40:
        return "There might be something special here! 😊"
    else:
        return "Friendship is also a beautiful thing! 🌹"

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    name1 = ""
    name2 = ""
    message = ""

    init_db()

    if request.method == "POST":
        name1 = request.form.get("name1", "").strip()
        name2 = request.form.get("name2", "").strip()

        if not name1 or not name2 or len(name1) > 80 or len(name2) > 80:
            return "Please enter two valid names (maximum 80 characters).", 400

        result = calculate_love(name1, name2)
        message = get_message(result)

        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSERT INTO calculations (name1, name2, percentage) VALUES (?, ?, ?)",
                (name1, name2, result)
            )

    with sqlite3.connect(DB_PATH) as conn:
        history = conn.execute(
            "SELECT name1, name2, percentage FROM calculations ORDER BY id DESC LIMIT 5"
        ).fetchall()

    return render_template_string(
        HTML,
        result=result,
        name1=name1,
        name2=name2,
        message=message,
        history=history
    )

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)