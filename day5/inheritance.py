
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def describe(self):
        print("\n--- STUDENT DETAILS ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def describe(self):
        print("\n--- TEACHER DETAILS ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Subject:", self.subject)


while True:
    print("\n--- PERSON MENU ---")
    print("1. Create Student")
    print("2. Create Teacher")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        student_id = input("Enter student ID: ")

        s = Student(name, age, student_id)
        s.describe()

    elif choice == "2":
        name = input("Enter teacher name: ")
        age = int(input("Enter age: "))
        subject = input("Enter subject: ")

        t = Teacher(name, age, subject)
        t.describe()

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
