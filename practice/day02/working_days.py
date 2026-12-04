from datetime import date, timedelta

def next_working_day(input_date):
    next_day = input_date + timedelta(days=1)

    if next_day.weekday() == 6:
        next_day += timedelta(days=1)

    return next_day


# today = date.today()
# result = next_working_day(today)

input_date = input("Enter date (YYYY-MM-DD): ")

input_date = date.fromisoformat(input_date)

result = next_working_day(input_date)

print("Next working day:", result)
