from flask import Flask, request, jsonify, send_file
import sqlite3
import qrcode
import os
from datetime import datetime

app = Flask(__name__)
DB = "database.db"

# ---------------- DATABASE SETUP ----------------
def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        student_id TEXT UNIQUE
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------------- QR GENERATION ----------------
@app.route("/generate_qr")
def generate_qr():
    qr_data = "APOTICA_ATTENDANCE_ACTIVE"
    img = qrcode.make(qr_data)
    path = "qr.png"
    img.save(path)
    return send_file(path, mimetype="image/png")

# ---------------- STUDENT CHECK-IN ----------------
@app.route("/checkin", methods=["POST"])
def checkin():
    data = request.json
    name = data["name"]
    student_id = data["student_id"]

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("INSERT OR IGNORE INTO students (name, student_id) VALUES (?,?)",
                (name, student_id))

    cur.execute("INSERT INTO attendance (student_id, timestamp) VALUES (?,?)",
                (student_id, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    conn.commit()
    conn.close()

    return jsonify({"status": "success", "message": "Attendance recorded"})

# ---------------- ADMIN VIEW ----------------
@app.route("/records")
def records():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("""
    SELECT students.name, attendance.student_id, attendance.timestamp
    FROM attendance
    JOIN students ON students.student_id = attendance.student_id
    ORDER BY attendance.timestamp DESC
    """)

    rows = cur.fetchall()
    conn.close()

    return jsonify(rows)

# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
