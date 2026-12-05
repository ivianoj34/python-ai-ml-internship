
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited successfully!")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print("Amount withdrawn successfully!")

    def display_balance(self):
        print("Current Balance:", self.balance)


account = BankAccount()

while True:
    print("\n--- BANK ACCOUNT MENU ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            account.deposit(amount)
        else:
            print("Enter a valid amount!")

    elif choice == 2:
        amount = float(input("Enter withdrawal amount: "))
        if amount > 0:
            account.withdraw(amount)
        else:
            print("Enter a valid amount!")

    elif choice == 3:
        account.display_balance()

    elif choice == 4:
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice!")
