
balance = 1000

while True:
    print("\n----- ATM MENU -----")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Current Balance:", balance)

    elif choice == 2:
        amount = int(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print("Amount Deposited Successfully")
        else:
            print("Invalid Amount")

    elif choice == 3:
        amount = int(input("Enter withdrawal amount: "))
        if amount > 0 and amount <= balance:
            balance -= amount
            print("Please Collect Your Cash")
        else:
            print("Insufficient Balance or Invalid Amount")

    elif choice == 4:
        print("Thank You for Using ATM")
        break

    else:
        print("Invalid Choice")
