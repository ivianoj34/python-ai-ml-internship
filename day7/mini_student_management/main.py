from manager import StudentManager
from student import InvalidStudentError


def main():
    manager = StudentManager()

    while True:
        print("\\n--- STUDENT MANAGEMENT ---")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student marks")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                student_id = input("Student ID: ")
                name = input("Student name: ")
                marks = input("Marks (0-100): ")
                manager.add_student(student_id, name, marks)
                print("Student added successfully.")

            elif choice == "2":
                students = manager.get_all_students()
                if not students:
                    print("No student records found.")
                for student in students:
                    print(
                        f"ID: {student.student_id} | "
                        f"Name: {student.name} | Marks: {student.marks:g}"
                    )

            elif choice == "3":
                student = manager.find_student(input("Enter student ID: "))
                if student:
                    print(student.to_dict())
                else:
                    print("Student not found.")

            elif choice == "4":
                student_id = input("Enter student ID: ")
                marks = input("Enter new marks: ")
                manager.update_marks(student_id, marks)
                print("Marks updated.")

            elif choice == "5":
                manager.delete_student(input("Enter student ID: "))
                print("Student deleted.")

            elif choice == "6":
                print("Exiting Student Management.")
                break

            else:
                print("Invalid menu choice.")

        except InvalidStudentError as error:
            print("Input error:", error)
        except (OSError, ValueError) as error:
            print("Operation failed:", error)


if __name__ == "__main__":
    main()
