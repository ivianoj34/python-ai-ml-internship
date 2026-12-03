
n = int(input("Enter number of students: "))

marks = []

for i in range(n):
    mark = float(input(f"Enter marks of student {i + 1}: "))
    marks.append(mark)

if n > 0:
    average = sum(marks) / n

    print("\nStudent Marks:", marks)
    print(f"Average Marks: {average:.2f}")
    print("Highest Marks:", max(marks))
    print("Lowest Marks:", min(marks))

    print("Marks Above Average:")
    for mark in marks:
        if mark > average:
            print(mark, end=" ")

    print()

    sorted_marks = sorted(marks, reverse=True)

    print("Top 3 Marks:", sorted_marks[:3])
else:
    print("No student marks entered.")
