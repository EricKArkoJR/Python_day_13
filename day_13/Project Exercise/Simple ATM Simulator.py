balance = 1000  # starting balance

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        print("Your balance is:", balance)

    elif choice == "2":
        deposit = float(input("Enter amount to deposit: "))
        if deposit > 0:
            balance += deposit
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    elif choice == "3":
        withdraw = float(input("Enter amount to withdraw: "))
        if withdraw > balance:
            print("Insufficient balance!")
        elif withdraw <= 0:
            print("Invalid amount!")
        else:
            balance -= withdraw
            print("Withdrawal successful!")

    elif choice == "4":
        print("Thank you for using the ATM. Goodbye!")
        break

    else:
        print("Invalid option. Try again.")