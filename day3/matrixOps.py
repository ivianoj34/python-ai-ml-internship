
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("\nEnter elements of first matrix:")
A = []

for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"Enter element [{i}][{j}]: "))
        row.append(value)
    A.append(row)

print("\nEnter elements of second matrix:")
B = []

for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"Enter element [{i}][{j}]: "))
        row.append(value)
    B.append(row)

while True:
    print("\n--- MATRIX OPERATIONS ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Transpose")
    print("4. Display Matrices")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        result = []
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(A[i][j] + B[i][j])
            result.append(row)

        print("Matrix Addition:")
        for row in result:
            print(row)

    elif choice == 2:
        result = []
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(A[i][j] - B[i][j])
            result.append(row)

        print("Matrix Subtraction:")
        for row in result:
            print(row)

    elif choice == 3:
        print("Transpose of First Matrix:")
        for j in range(cols):
            for i in range(rows):
                print(A[i][j], end=" ")
            print()

    elif choice == 4:
        print("First Matrix:")
        for row in A:
            print(row)

        print("Second Matrix:")
        for row in B:
            print(row)

    elif choice == 5:
        print("Exiting Matrix Operations.")
        break

    else:
        print("Invalid choice. Try again.")
