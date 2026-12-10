
import pandas as pd
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"
DATA_DIR.mkdir(exist_ok=True)

random.seed(42)

# 1. PATIENT DATA CSV
patients = []

diagnoses = [
    "Diabetes",
    "Hypertension",
    "Asthma",
    "Heart Disease",
    "Migraine",
    "Arthritis"
]

for i in range(1, 101):
    appointment = datetime.now().date() + timedelta(
        days=random.randint(0, 15)
    )

    patients.append({
        "patient_id": f"P{i:03d}",
        "age": random.randint(18, 85),
        "gender": random.choice(["Male", "Female", "Other"]),
        "diagnosis": random.choice(diagnoses),
        "appointment_date": appointment.isoformat()
    })

pd.DataFrame(patients).to_csv(
    DATA_DIR / "patients.csv",
    index=False
)

# 2. DOCTOR SCHEDULE API DATA
specializations = [
    "Cardiology",
    "Neurology",
    "Dermatology",
    "General Medicine",
    "Orthopedics"
]

doctors = []

for i in range(1, 11):
    doctors.append({
        "doctor_id": f"D{i:03d}",
        "name": f"Dr. Doctor{i}",
        "specialization": random.choice(specializations),
        "available_slots": [
            "10:00",
            "11:00",
            "14:00",
            "15:00"
        ],
        "availability": "Available"
    })

doctor_data = {
    "doctors": doctors,
    "last_updated": datetime.now().isoformat()
}

with open(DATA_DIR / "doctor_schedule.json", "w") as f:
    json.dump(doctor_data, f, indent=4)

# 3. IOT DEVICE VITALS JSON DATA
vitals = []

for i in range(1, 101):
    patient_number = random.randint(1, 100)

    vitals.append({
        "device_id": f"IOT{i:03d}",
        "patient_id": f"P{patient_number:03d}",
        "heart_rate": random.randint(60, 110),
        "blood_pressure": (
            f"{random.randint(110, 140)}/"
            f"{random.randint(70, 90)}"
        ),
        "oxygen_level": random.randint(94, 100),
        "timestamp": datetime.now().isoformat()
    })

with open(DATA_DIR / "iot_vitals.json", "w") as f:
    json.dump(vitals, f, indent=4)

print("===================================")
print("MEDCARE DATASETS GENERATED")
print("===================================")
print(f"Patients: {len(patients)}")
print(f"Doctors: {len(doctors)}")
print(f"IoT readings: {len(vitals)}")
print(f"Dataset directory: {DATA_DIR}")
print("===================================")
