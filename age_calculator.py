# age_calculator.py
from datetime import datetime
def age_calculator():
    birthday = input("enter your birthday (yyyy-mm-dd):")
    try:
        birthday = datetime.strptime(birthday, "%y-%m-%d")
        today = datetime.today()
        age = today.year - birthday.year - ((today.month,birthday.day)<(birthday.month, birthday.day))
        print(f"you are {age} years old.")
    except ValueError:
        print("please enter date in yyyy-mm-dd format.")
        # Run it
        age_calculator()