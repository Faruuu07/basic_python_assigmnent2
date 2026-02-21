#Q12- MULTIPLICATION TABLE


print("\n===== Q12: MULTIPLICATION TABLE =====")

num = int(input("Enter number: "))
end = int(input("Enter range end: "))

for i in range(1, end + 1):
    print(f"{num} x {i} = {num * i}")