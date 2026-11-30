#Banking Application using if-else and while loop

balance = 0
choice = 0

while choice != 4:
    print("\n1.Deposit\n2.Withdraw\n3.Show balance\n4.Exit")

    choice = int(input("Select an option: "))

    if choice == 1:
        depo = int(input("Enter the amount to be deposited: "))
        if depo <= 0:
            print("Invalid amount")
        else:
            balance += depo
            print(f"Rs{depo} is deposited")

    elif choice == 2:
        withdraw = int(input("Enter the amount to withdraw: "))
        if withdraw <= 0:
            print("Invalid amount")
        elif withdraw > balance:
            print("Insufficient balance")
        else:
            balance -= withdraw
            print(f"Rs{withdraw} is withdrawn")

    elif choice == 3:
        print(f"Your balance is Rs{balance}")

    elif choice == 4:
        print("Thank you! Goodbye.")

    else:
        print("Invalid option, try again")




