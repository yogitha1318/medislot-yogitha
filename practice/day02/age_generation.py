from datetime import datetime

def age_from_dob(dob):
    dob_date = datetime.strptime(dob, "%Y-%m-%d")
    now = datetime.now()
    age = now.year - dob_date.year - ((now.month, now.day) < (dob_date.month, dob_date.day))
    return age

print(age_from_dob("2000-08-20"))
print(age_from_dob("2004-12-12"))