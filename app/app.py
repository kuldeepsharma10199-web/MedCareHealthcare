
from flask import Flask, jsonify, render_template, request, redirect, url_for, session, flash
import pandas as pd
import json
import os
from functools import wraps
from datetime import date
from werkzeug.security import check_password_hash
import pymysql
from dotenv import load_dotenv

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

load_dotenv(os.path.join(BASE_DIR, ".env"), override=False)

app.secret_key = os.getenv("SECRET_KEY")
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)

def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if session.get("authenticated") is not True:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped_view


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        saved_username = os.getenv("APP_USERNAME", "")
        saved_hash = os.getenv("APP_PASSWORD_HASH", "")

        if username == saved_username and saved_hash and check_password_hash(saved_hash, password):
            session.clear()
            session["authenticated"] = True
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.")

    return render_template("login.html")


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))


def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        connect_timeout=10,
        cursorclass=pymysql.cursors.DictCursor
    )


def load_data():
    conn = get_db_connection()

    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT patient_id, age, gender, diagnosis, appointment_date
                FROM patients
                ORDER BY patient_id
            """)
            patients_data = cur.fetchall()

            cur.execute("""
                SELECT doctor_id, name, specialization,
                       available_slots, availability
                FROM doctors
                ORDER BY doctor_id
            """)
            doctors = cur.fetchall()

            cur.execute("""
                SELECT device_id, patient_id, heart_rate,
                       blood_pressure, oxygen_level,
                       reading_timestamp AS timestamp
                FROM iot_vitals
                ORDER BY reading_timestamp DESC
            """)
            readings = cur.fetchall()

        for doctor in doctors:
            slots = doctor["available_slots"]
            doctor["available_slots"] = (
                json.loads(slots) if isinstance(slots, str) else slots
            )

        return pd.DataFrame(patients_data), doctors, readings

    finally:
        conn.close()


@app.route("/")
@login_required
def dashboard():
    patients, doctors, readings = load_data()

    patient_inflow = []
    if "appointment_date" in patients.columns:
        inflow = (
            patients["appointment_date"]
            .dropna()
            .astype(str)
            .value_counts()
            .sort_index()
        )
        patient_inflow = [
            {"date": day, "count": int(count)}
            for day, count in inflow.items()
        ]

    stats = {
        "patients": len(patients),
        "doctors": len(doctors),
        "iot_readings": len(readings),
        "available_doctors": sum(
            1 for doctor in doctors
            if doctor.get("availability", "").lower() == "available"
        )
    }

    return render_template(
        "dashboard.html",
        stats=stats,
        patients=patients.head(10).to_dict(orient="records"),
        doctors=doctors,
        readings=readings[:10],
        patient_inflow=patient_inflow
    )


@app.route("/api/patients")
@login_required
def patient_api():
    patients, _, _ = load_data()
    return jsonify(patients.to_dict(orient="records"))


@app.route("/api/doctors")
@login_required
def doctor_api():
    _, doctors, _ = load_data()
    return jsonify(doctors)


@app.route("/api/vitals")
@login_required
def vitals_api():
    _, _, readings = load_data()
    return jsonify(readings)




@app.route("/appointments", methods=["GET", "POST"])
@login_required
def appointments():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            if request.method == "POST":
                patient_id = request.form.get("patient_id", "").strip()
                doctor_id = request.form.get("doctor_id", "").strip()
                appointment_date = request.form.get("appointment_date", "")
                appointment_time = request.form.get("appointment_time", "")

                if not all([patient_id, doctor_id, appointment_date, appointment_time]):
                    flash("Please complete all appointment fields.")
                else:
                    try:
                        date.fromisoformat(appointment_date)
                        if appointment_date < date.today().isoformat():
                            raise ValueError()
                    except ValueError:
                        flash("Please select a valid future date.")
                        return redirect(url_for("appointments"))

                    cur.execute(
                        "SELECT patient_id FROM patients WHERE patient_id=%s",
                        (patient_id,)
                    )
                    patient = cur.fetchone()

                    cur.execute(
                        "SELECT doctor_id, available_slots, availability "
                        "FROM doctors WHERE doctor_id=%s",
                        (doctor_id,)
                    )
                    doctor = cur.fetchone()

                    if not patient or not doctor:
                        flash("Please select a valid patient and doctor.")
                    else:
                        slots = doctor["available_slots"]
                        slots = json.loads(slots) if isinstance(slots, str) else slots

                        if doctor["availability"].lower() != "available" or appointment_time not in slots:
                            flash("That doctor or consultation slot is unavailable.")
                        else:
                            cur.execute("""
                                SELECT appointment_id FROM appointments
                                WHERE doctor_id=%s
                                  AND appointment_date=%s
                                  AND appointment_time=%s
                                  AND status='Scheduled'
                            """, (doctor_id, appointment_date, appointment_time))

                            if cur.fetchone():
                                flash("This consultation slot is already booked.")
                            else:
                                cur.execute("""
                                    INSERT INTO appointments
                                    (patient_id, doctor_id, appointment_date,
                                     appointment_time, consultation_type, status)
                                    VALUES (%s, %s, %s, %s, 'Teleconsultation', 'Scheduled')
                                """, (patient_id, doctor_id, appointment_date, appointment_time))
                                conn.commit()
                                flash("Teleconsultation appointment booked successfully!")
                                return redirect(url_for("appointments"))

            cur.execute("""
                SELECT patient_id FROM patients ORDER BY patient_id
            """)
            patients = cur.fetchall()

            cur.execute("""
                SELECT doctor_id, name, specialization, available_slots, availability
                FROM doctors ORDER BY doctor_id
            """)
            doctors = cur.fetchall()

            for doctor in doctors:
                slots = doctor["available_slots"]
                doctor["available_slots"] = (
                    json.loads(slots) if isinstance(slots, str) else slots
                ) or []

            cur.execute("""
                SELECT a.appointment_id, a.patient_id, a.doctor_id,
                       d.name AS doctor_name, a.appointment_date,
                       a.appointment_time, a.consultation_type, a.status
                FROM appointments a
                JOIN doctors d ON a.doctor_id = d.doctor_id
                ORDER BY a.appointment_date DESC, a.appointment_time DESC
            """)
            booked = cur.fetchall()

        return render_template(
            "appointments.html",
            patients=patients,
            doctors=doctors,
            booked=booked
        )
    finally:
        conn.close()

@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({
            "status": "healthy",
            "service": "MedCare Healthcare",
            "database": "connected"
        })
    except Exception:
        app.logger.exception("Database health check failed")
        return jsonify({
            "status": "unhealthy",
            "database": "disconnected"
        }), 503


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
