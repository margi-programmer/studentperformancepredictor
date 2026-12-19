from flask import Flask, render_template, request, redirect, url_for
import joblib
import pandas as pd
import sqlite3
from datetime import datetime

# Create Flask application
app = Flask(__name__)

# Load saved model and scaler
model = joblib.load("models/model.pkl")
scaler = joblib.load("models/scaler.pkl")


# ==============================
# DATABASE
# ==============================

def create_database():
    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hours_studied REAL,
            attendance REAL,
            previous_score REAL,
            sleep_hours REAL,
            practice_papers REAL,
            predicted_performance REAL,
            prediction_date TEXT
        )
    """)

    conn.commit()
    conn.close()


# Create database and table when application starts
create_database()


# ==============================
# HOME PAGE
# ==============================

@app.route("/")
def home():
    return render_template("index.html")


# ==============================
# PREDICTION
# ==============================

@app.route("/predict", methods=["POST"])
def predict():

    # Get values from the form
    hours_studied = float(request.form["Hours_Studied"])
    attendance = float(request.form["Attendance"])
    previous_score = float(request.form["Previous_Score"])
    sleep_hours = float(request.form["Sleep_Hours"])
    practice_papers = float(request.form["Practice_Papers"])

    # Create DataFrame
    student_data = pd.DataFrame({
        "Hours_Studied": [hours_studied],
        "Attendance": [attendance],
        "Previous_Score": [previous_score],
        "Sleep_Hours": [sleep_hours],
        "Practice_Papers": [practice_papers]
    })

    # Scale the input
    student_scaled = scaler.transform(student_data)

    # Make prediction
    prediction = model.predict(student_scaled)

    # Round prediction
    prediction = round(prediction[0], 2)

    # ==============================
    # SAVE DATA INTO SQLITE
    # ==============================

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions (
            hours_studied,
            attendance,
            previous_score,
            sleep_hours,
            practice_papers,
            predicted_performance,
            prediction_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        hours_studied,
        attendance,
        previous_score,
        sleep_hours,
        practice_papers,
        prediction,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

    # Display prediction
    return render_template(
        "index.html",
        prediction=prediction
    )

# ==============================
# PREDICTION HISTORY
# ==============================

@app.route("/history")
def history():

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM predictions
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        records=records
    )
# ==============================
# DELETE PREDICTION
# ==============================

@app.route("/delete/<int:id>", methods=["POST"])
def delete_prediction(id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM predictions WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("history"))

# ==============================
# RUN APPLICATION
# ==============================

if __name__ == "__main__":
    app.run(debug=True)