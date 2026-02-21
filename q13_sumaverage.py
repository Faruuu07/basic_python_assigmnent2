#Q13- SUM AND AVERAGE

print("\n===== Q13: SUM AND AVERAGE =====")

count = int(input("How many numbers? "))

numbers = []

for i in range(count):
    n = float(input(f"Enter number {i+1}: "))
    numbers.append(n)

total = sum(numbers)
average = total / count

print("Sum:", total)
print("Average:", average)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))