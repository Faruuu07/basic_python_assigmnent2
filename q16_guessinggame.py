#Q16 - NUMBER GUESSING GAME


import random

print("\n===== Q16: NUMBER GUESSING GAME =====")

while True:
    number = random.randint(1, 100)
    attempts = 7

    print("Guess number between 1 and 100")

    while attempts > 0:
        guess = int(input("Enter guess: "))

        if guess == number:
            print("Correct! You guessed it.")
            break

        elif guess > number:
            print("Too High!")

        else:
            print("Too Low!")

        attempts -= 1
        print("Attempts left:", attempts)

    if attempts == 0:
        print("Game Over. Number was:", number)

    again = input("Play again? (yes/no): ")
    if again.lower() != "yes":
        break