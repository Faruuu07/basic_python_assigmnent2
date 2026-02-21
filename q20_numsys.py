
#Q20 - NUMBER SYSTEM FUNCTIONS

def factorial(n):
    if n < 0:
        return "Not possible"
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
    return a

def sum_of_digits(n):
    total = 0
    for digit in str(n):
        total += int(digit)
    return total

def reverse_number(n):
    return int(str(n)[::-1])

def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = 0
    for d in digits:
        total += int(d) ** power
    return total == n

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return abs(a*b) // gcd(a, b)

def is_perfect_number(n):
    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i
    return total == n


print("\n===== Q20: NUMBER SYSTEM FUNCTIONS =====")

n = int(input("Enter a number: "))
print("Factorial:", factorial(n))
print("Prime:", is_prime(n))
print("Fibonacci:", fibonacci(n))
print("Sum of digits:", sum_of_digits(n))
print("Reverse:", reverse_number(n))
print("Armstrong:", is_armstrong(n))
print("Perfect Number:", is_perfect_number(n))