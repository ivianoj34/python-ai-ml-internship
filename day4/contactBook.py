contacts = {}

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. List Contacts")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter name: ")
        phone = input("Enter phone number: ")

        contacts[name] = phone

        print("Contact added successfully!")

    elif choice == 2:
        name = input("Enter name to search: ")

        if name in contacts:
            print("Phone Number:", contacts[name])
        else:
            print("Contact not found!")

    elif choice == 3:
        name = input("Enter name to delete: ")

        if name in contacts:
            del contacts[name]
            print("Contact deleted!")
        else:
            print("Contact not found!")

    elif choice == 4:
        if contacts:
            for name, phone in contacts.items():
                print(name, ":", phone)
        else:
            print("Contact book is empty!")

    elif choice == 5:
        print("Exiting Contact Book...")
        break

    else:
        print("Invalid choice!")