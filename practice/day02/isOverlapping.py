from datetime import datetime
def isOverlapping(slot1, slot2):
    time_s1_start = datetime. strptime(slot1[0], "%H:%M")
    time_s1_end = datetime. strptime(slot1[1], "%H:%M")
    time_s2_start = datetime. strptime(slot2[0], "%H:%M")
    time_s2_end = datetime. strptime(slot2[1], "%H:%M")

    if(time_s1_start < time_s2_end and time_s2_start < time_s1_end):
        return True
    return False

print(isOverlapping(("9:00","9:30"),("9:15","9:45")))
print(isOverlapping(("10:00","10:30"),("11:00","11:15")))
print(isOverlapping(("12:15","12:45"),("12:00","12:30")))