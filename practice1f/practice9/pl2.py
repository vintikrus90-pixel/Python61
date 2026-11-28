from datetime import datetime, timedelta

def add_weekdays(start_date, num_days):
    current_date = start_date
    while num_days > 0:
        current_date += timedelta(days=1)
        if current_date.weekday() < 5:
            num_days -= 1
    return current_date

date_now = datetime.now()

delivery_date = add_weekdays(date_now, 5)

print(f"Дата доставки: {delivery_date.strftime('%Y-%m-%d %H:%M:%S')}")
