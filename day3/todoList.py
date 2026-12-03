
tasks = []

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Mark Task as Done")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        task = input("Enter the task: ")
        tasks.append({"name": task, "done": False})
        print("Task added successfully!")

    elif choice == 2:
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for i in range(len(tasks)):
                status = "Done" if tasks[i]["done"] else "Not Done"
                print(i + 1, ".", tasks[i]["name"], "-", status)

    elif choice == 3:
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i]["name"])

            num = int(input("Enter task number to remove: "))

            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                print("Task removed successfully!")
            else:
                print("Invalid task number.")

    elif choice == 4:
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i]["name"])

            num = int(input("Enter task number to mark as done: "))

            if 1 <= num <= len(tasks):
                tasks[num - 1]["done"] = True
                print("Task marked as completed!")
            else:
                print("Invalid task number.")

    elif choice == 5:
        print("Exiting To-Do List.")
        break

    else:
        print("Invalid choice. Try again.")
