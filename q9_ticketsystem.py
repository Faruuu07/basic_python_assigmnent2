#Q9 - TICKET PRICING

print("\n===== Q9: MOVIE TICKET SYSTEM =====")

age = int(input("Enter age: "))
tickets = int(input("Number of tickets: "))
day = input("Enter day: ")

if age < 3:
    price = 0
elif age <= 12:
    price = 150
elif age <= 59:
    price = 300
else:
    price = 200

total = price * tickets

if day.lower() in ["friday", "saturday", "sunday"]:
    total = total * 0.8

print("Total amount:", total)
