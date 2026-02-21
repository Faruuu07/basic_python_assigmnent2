#Q5 - BILL SPLITTER

print("\n===== Q5: BILL SPLITTER =====")

try:
    total = float(input("Enter total bill: "))
    people = int(input("Enter number of people: "))
    tax_percent = float(input("Enter tax %: "))
    tip_percent = float(input("Enter tip %: "))

    tax = total * tax_percent / 100
    after_tax = total + tax
    tip = after_tax * tip_percent / 100
    final_total = after_tax + tip
    per_person = final_total / people

    print("Total Bill:", final_total)
    print("Each Person Pays:", per_person)

except:
    print("Invalid input!")
