from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/", methods=["POST"])
def ussd_callback():
    phone_number = request.form.get("phoneNumber", "")

    if not phone_number:
        return "CON Please provide a phone number."

    conn = sqlite3.connect('student_portal.db')  # Use your actual DB filename
    cursor = conn.cursor()

    cursor.execute("SELECT name, balance, results FROM students WHERE phone_number = ?", (phone_number,))
    student = cursor.fetchone()

    if student:
        name, balance, results = student
        response = f"Welcome {name}!\n1. Check Balance\n2. Check Results"
    else:
        response = "Student not found."

    conn.close()
    return f"CON {response}"

if __name__ == "__main__":
    app.run(port=5000, debug=True)
