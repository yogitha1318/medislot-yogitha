def free_slots(all_slots, booked_slots):
    return all_slots.difference(booked_slots)

    #result=[]
    # for slot in all_slots:
    #     if slot not in booked_slots:
    #         result.append(slot)
    # return result
    
    


all_slots = {
    "09:00",
    "09:15",
    "09:30",
    "09:45",
    "10:00",
    "10:15"
}
booked_slots = {
    "09:15",
    "09:45",
    "10:15"
}
print(free_slots(all_slots, booked_slots))
