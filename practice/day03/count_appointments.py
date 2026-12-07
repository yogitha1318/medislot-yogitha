def count_appointments(appointments, date):
    result={}
    
    for appointment in appointments:
        doctor_name= appointment.get("doctor")
        appoint_date= appointment.get("date")

        if date == appoint_date:
            if doctor_name not in result:
                result[doctor_name]= 0
            result[doctor_name]+=1



    return result

appointments = [
    {"doctor": "Ravi", "date": "2026-12-07"},
    {"doctor": "Priya", "date": "2026-12-07"},
    {"doctor": "Ravi", "date": "2026-12-07"},
    {"doctor": "Kiran", "date": "2026-12-07"},
    {"doctor": "Priya", "date": "2026-12-07"},
    {"doctor": "Ravi", "date": "2026-12-08"}
]

print(count_appointments(appointments,"2026-12-07" ))