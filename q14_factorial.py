#Q14 - FACTORIAL CALCULATOR

print("\n===== Q14: FACTORIAL =====")

num = int(input("Enter number: "))

if num < 0:
    print("Factorial not possible for negative numbers")

elif num == 0:
    print("0! = 1")

else:
    fact = 1
    steps = ""
    for i in range(num, 0, -1):
        fact *= i
        steps += str(i)
        if i != 1:
            steps += " x "

    print(f"{num}! = {steps} = {fact}")