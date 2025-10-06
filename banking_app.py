# banking_app.py
def banking_app():
    balance = 0
    while True:
        print("\n--- Simple Banking App---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")
        choice = input("Choose an option:")
        if choice == "1":
            amount = float(input("Enter deposit amount:"))
            balance += amount
            print(f"Deposited${amount}. New balance: ${balance}")
        elif choice == "2":
            amount = float(input("Enter withdrawal amount:"))
            if amount > balance:
                print(f"Insufficient funds!")
            else:
                balance -= amount
                print(f"Withdrew${amount}. New balance: ${balance}")
        elif choice == "3":
            print(f"Current balance:${balance}")
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("invalid choice, try again.")
            # Run it
            banking_app()
            