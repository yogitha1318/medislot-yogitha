def sort_patients_by_appointment(patients_data):
    result= sorted(patients_data, key =lambda x: x[1])
    return result

patients_data= [("Ravi",'09:15'),("Priya",'09:00'),("Ramu",'10:15')]

print(sort_patients_by_appointment(patients_data))
