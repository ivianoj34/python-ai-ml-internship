
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.courses = []

    def enroll(self, course):
        if course not in self.courses:
            self.courses.append(course)
            print("Enrolled successfully!")
        else:
            print("Already enrolled in this course!")


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)


student = Student(input("Enter student name: "),
                  input("Enter student ID: "))

courses = []

while True:
    print("\n--- STUDENT COURSE MENU ---")
    print("1. Add Course")
    print("2. Enroll in Course")
    print("3. Display Student Courses")
    print("4. Display Course Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter course name: ")
        courses.append(Course(name))
        print("Course added successfully!")

    elif choice == "2":
        if not courses:
            print("No courses available!")
            continue

        print("\nAvailable Courses:")
        for i, course in enumerate(courses):
            print(i + 1, course.course_name)

        num = int(input("Select course number: "))

        if 1 <= num <= len(courses):
            selected_course = courses[num - 1]
            student.enroll(selected_course.course_name)
            selected_course.add_student(student)
        else:
            print("Invalid course number!")

    elif choice == "3":
        print("\nStudent:", student.name)
        print("Enrolled Courses:", student.courses)

    elif choice == "4":
        for course in courses:
            print("\nCourse:", course.course_name)
            print("Students:", [s.name for s in course.students])

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
