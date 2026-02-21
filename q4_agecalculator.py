# Q4 - Age Calculator
# Written by Farhan Shariff

from datetime import datetime

try:
    year_of_birth = int(input("Enter your birth year: "))
    
    current_year = datetime.now().year
    user_age = current_year - year_of_birth

    if user_age < 0:
        print("Invalid birth year entered!")
    else:
        print("Current Age:", user_age)
        print("Age in Months:", user_age * 12)
        print("Age in Days:", user_age * 365)
        print("Age in Hours:", user_age * 365 * 24)
        print("Age in Minutes:", user_age * 365 * 24 * 60)
        print("Years left to reach 100:", 100 - user_age)

except ValueError:
    print("Please enter a valid number!")