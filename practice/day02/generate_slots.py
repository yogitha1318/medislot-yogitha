# def generate_py()
from datetime import datetime, timedelta

def generate_slots(start_time, end_time, range_minutes):
    result_timings= []
    str_start_time= datetime.strptime(start_time, "%H:%M")
    str_end_time = datetime.strptime(end_time, "%H:%M")
    
    current_time= str_start_time
    while (current_time <= str_end_time):
        #temp_time= current_time. strftime("%H:%M")
        result_timings.append(current_time. strftime("%H:%M"))
        current_time+= timedelta(minutes= range_minutes)
        
    return result_timings


print(generate_slots("9:00","13:00", 15))