def group_doctors(doctors):
    
    result = {}
    for doctor in doctors:
        name= doctor.get("name")
        spec= doctor.get("specialization")

        if spec not in result:
            result[spec]= []

        result[spec].append(name)

    return result




doctors = [
    {"name": "Ravi", "specialization": "Cardiology"},
    {"name": "Priya", "specialization": "Dental"},
    {"name": "Kiran", "specialization": "Cardiology"},
    {"name": "Anu", "specialization": "Neurology"},
    {"name": "Rahul", "specialization": "Dental"}
]
print(group_doctors(doctors))