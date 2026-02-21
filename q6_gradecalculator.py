# Q6- GRADE CALCULATOR

print("\n===== Q6: GRADE CALCULATOR =====")

marks = []
for i in range(1, 6):
    m = float(input(f"Enter marks for subject {i}: "))
    marks.append(m)

total = sum(marks)
percentage = total / 5

print("Total:", total)
print("Percentage:", percentage)

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)

if all(m >= 40 for m in marks):
    print("Result: PASS")
else:
    print("Result: FAIL")