#Q15 - PRIME NUMBER CHECKER

print("\n===== Q15: PRIME CHECKER =====")

num = int(input("Enter a number: "))

if num <= 1:
    print("Not Prime")

elif num == 2:
    print("Prime")

else:
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime")
    else:
        print("Not Prime")


# Range Part
start = int(input("Enter start range: "))
end = int(input("Enter end range: "))

print("Prime numbers in range:")

for n in range(start, end + 1):
    if n > 1:
        for i in range(2, n):
            if n % i == 0:
                break
        else:
            print(n, end=" ")
print()