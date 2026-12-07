import csv
from datetime import datetime
from collections import defaultdict

EXPENSE_FILE = "expenses.csv"

def add_expense():
    date = input("Date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(input("Amount: "))
        if amount < 0:
            print("Amount cannot be negative.")
            return
        category = input("Category: ")
        with open(EXPENSE_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(["date", "amount", "category"])
            writer.writerow([date, amount, category])
        print("Expense saved.")
    except ValueError:
        print("Enter a valid date and amount.")

def view_expenses():
    try:
        with open(EXPENSE_FILE, "r", newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        if not rows:
            print("No expenses found.")
            return
        for row in rows:
            print(row["date"], row["category"], row["amount"])
    except FileNotFoundError:
        print("No expense file found yet.")

def monthly_total():
    totals = defaultdict(float)
    try:
        with open(EXPENSE_FILE, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                month = row["date"][:7]
                totals[month] += float(row["amount"])
        if not totals:
            print("No expenses found.")
        else:
            for month, total in sorted(totals.items()):
                print(month, "total:", round(total, 2))
    except FileNotFoundError:
        print("No expense file found yet.")

def main():
    while True:
        print("\\n--- EXPENSE TRACKER ---")
        print("1. Add expense\\n2. View expenses\\n3. Monthly total\\n4. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_total()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
