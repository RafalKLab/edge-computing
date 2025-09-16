# server.py
from flask import Flask, request, jsonify
from datetime import datetime
import sqlite3
import jwt

DB_PATH = "activity.db"
ACTIVE_THRESHOLD = 20  # min keystrokes per 15 min considered active
BUSY_RATIO = 0.8  # 80%

JWT_SECRET = "supersecret"
JWT_ALG = "HS256"

app = Flask(__name__)

# init sqlite
conn = sqlite3.connect(DB_PATH, check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS activity
             (user_id TEXT, interval_start TEXT, interval_end TEXT, key_count INT, status TEXT)''')
conn.commit()

clients_data = {}

def evaluate_interval(interval_start, interval_end):
    global clients_data
    total_clients = len(clients_data)
    if total_clients == 0:
        return

    active_clients = sum(1 for count in clients_data.values() if count >= ACTIVE_THRESHOLD)

    active_ratio = active_clients / total_clients
    statuses = {}

    if active_ratio >= BUSY_RATIO:
        # working hours
        for user_id, count in clients_data.items():
            statuses[user_id] = "WORKING" if count >= ACTIVE_THRESHOLD else "ABSENT"
    else:
        # non-working hours
        for user_id, count in clients_data.items():
            statuses[user_id] = "OVERTIME" if count >= ACTIVE_THRESHOLD else "OFF_HOURS"

    # save to DB
    for user_id, status in statuses.items():
        c.execute("INSERT INTO activity VALUES (?, ?, ?, ?, ?)",
                  (user_id, interval_start, interval_end, clients_data[user_id], status))
    conn.commit()
    print(f"Processed interval {interval_start} - {interval_end}: {statuses}")
    clients_data.clear()

@app.route("/upload", methods=["POST"])
def upload():
    global clients_data
    data = request.json
    # payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])
    user_id = data["user_id"]
    interval_start = data["interval_start"]
    interval_end = data["interval_end"]

    decoded = jwt.decode(data["token"], JWT_SECRET, algorithms=[JWT_ALG])
    key_count = len(decoded["keystrokes"])

    clients_data[user_id] = key_count
    # for simplicity, evaluate every 15 min based on first upload
    evaluate_interval(interval_start, interval_end)
    return jsonify({"status": "ok"})

# ------------------ New endpoint ------------------ #
@app.route("/report/<user_id>", methods=["GET"])
def user_report(user_id):
    """
    Returns the number of times the user was:
    - WORKING: active during working hours
    - ABSENT: inactive during working hours
    - OVERTIME: active outside working hours
    - OFF_HOURS: inactive outside working hours
    """
    c.execute("SELECT status FROM activity WHERE user_id=?", (user_id,))
    rows = c.fetchall()

    summary = {"WORKING":0, "ABSENT":0, "OVERTIME":0, "OFF_HOURS":0}

    for (status,) in rows:
        if status in summary:
            summary[status] += 1

    return jsonify({"user_id": user_id, "summary": summary})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
