#Q17 - PALINDROME CHECKER


print("\n===== Q17: PALINDROME CHECKER =====")

text = input("Enter word or number: ")

original = text
reversed_text = text[::-1]

print("Original:", original)
print("Reversed:", reversed_text)

if original.lower() == reversed_text.lower():
    print("PALINDROME")
else:
    print("NOT PALINDROME")