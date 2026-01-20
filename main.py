import datetime, bday_messages
today = datetime.date.today()
next_birthday = datetime.date(today.year, 2, 20)  
time_difference = next_birthday - today
days_away = time_difference.days

if today == next_birthday:
    print("Happy Birthday!")
    print(bday_messages.random_message)
else:
    print(f"My next birthday is in {days_away} days.")