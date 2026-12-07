import json
def save_appointments_Json(appointments):

    with open("appointments.json", "w") as file:
        json.dump(appointments, file)

    print("Successfully Saved into Json")

def read_json():
    try:
        with open("appointments.json", "r") as file:
            print(json.load(file))
    # For handling Corrupted Json file
    except json.JSONDecodeError as e:
        print("Invalid Json")
        print("Error:",e)
    except FileNotFoundError as e:
        print("File Not Found")
        print("Error:", e)



appointments = [
    {
        "patient_name": "Ravi",
        "doctor_name": "Dr. Priya",
        "date": "2026-12-08",
        "time": "10:00"
    },
    {
        "patient_name": "Anu",
        "doctor_name": "Dr. Kumar",
        "date": "2026-12-08",
        "time": "11:00"
    }
]


save_appointments_Json(appointments)
read_json()