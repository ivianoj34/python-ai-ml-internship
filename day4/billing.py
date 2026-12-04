items = []

while True:
    print("\n--- BILLING SYSTEM ---")
    print("1. Add Item")
    print("2. Display Bill")
    print("3. Calculate Total")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter item name: ")
        price = float(input("Enter item price: "))
        qty = int(input("Enter quantity: "))

        item = {
            "item": name,
            "price": price,
            "qty": qty
        }

        items.append(item)

        print("Item added successfully!")

    elif choice == 2:
        print("\n--- BILL DETAILS ---")

        for item in items:
            amount = item["price"] * item["qty"]

            print(item["item"],
                  "Price:", item["price"],
                  "Quantity:", item["qty"],
                  "Amount:", amount)

    elif choice == 3:
        totals = {
            item["item"]: item["price"] * item["qty"]
            for item in items
        }

        total = sum(totals.values())

        print("Item Totals:", totals)
        print("Grand Total: Rs.", total)

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")