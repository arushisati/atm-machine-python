print("********************* ATM MACHINE *********************")

balance = 5000

while True:

    print("\n========== MENU ==========")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print(f"\nCurrent Balance: ₹{balance}")

    elif choice == 2:
        amount = float(input("Enter deposit amount: ₹"))

        if amount > 0:
            balance += amount
            print("✅ Money Deposited Successfully!")
            print(f"Current Balance: ₹{balance}")
        else:
            print("❌ Invalid Amount!")

    elif choice == 3:
        amount = float(input("Enter withdraw amount: ₹"))

        if amount <= 0:
            print("❌ Invalid Amount!")

        elif amount <= balance:
            balance -= amount
            print("✅ Money Withdrawn Successfully!")
            print(f"Current Balance: ₹{balance}")

        else:
            print("❌ Insufficient Balance!")

    elif choice == 4:
        print("\n🙏 Thank you for using our ATM.")
        break

    else:
        print("❌ Invalid Choice! Please enter a number between 1 and 4.")
