#Q10- SIMPLE ATM

print("\n===== Q10: ATM SIMULATOR =====")

balance = 10000

while True:
    print("1.Check Balance 2.Deposit 3.Withdraw 4.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amt = float(input("Enter amount to deposit: "))
        balance += amt

    elif choice == "3":
        amt = float(input("Enter amount to withdraw: "))
        if balance - amt >= 500:
            balance -= amt
            print("Withdrawal successful")
        else:
            print("Minimum balance must remain 500")

    elif choice == "4":
        break

    else:
        print("Invalid choice")