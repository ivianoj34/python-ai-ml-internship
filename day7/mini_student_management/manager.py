import json
import logging
from pathlib import Path

from student import InvalidStudentError, Student

logging.basicConfig(
    filename="student_management.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = Path(filename)
        self.students = {}
        self.load()

    def load(self):
        try:
            with self.filename.open("r", encoding="utf-8") as file:
                records = json.load(file)
            self.students = {
                record["student_id"]: Student.from_dict(record)
                for record in records
            }
            logging.info("Loaded %s student records.", len(self.students))
        except FileNotFoundError:
            self.students = {}
            logging.info("Student data file does not exist yet.")
        except (json.JSONDecodeError, KeyError, TypeError, InvalidStudentError):
            self.students = {}
            logging.exception("Could not read student data. Starting with empty data.")

    def save(self):
        self.filename.parent.mkdir(parents=True, exist_ok=True)
        temporary_file = self.filename.with_suffix(self.filename.suffix + ".tmp")
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(
                [student.to_dict() for student in self.students.values()],
                file,
                indent=4,
            )
        temporary_file.replace(self.filename)
        logging.info("Saved %s student records.", len(self.students))

    def add_student(self, student_id, name, marks):
        student = Student(student_id, name, marks)
        if student.student_id in self.students:
            raise InvalidStudentError("A student with this ID already exists.")
        self.students[student.student_id] = student
        self.save()
        logging.info("Added student %s.", student.student_id)

    def get_all_students(self):
        return list(self.students.values())

    def find_student(self, student_id):
        return self.students.get(str(student_id).strip())

    def update_marks(self, student_id, marks):
        student = self.find_student(student_id)
        if student is None:
            raise InvalidStudentError("Student ID not found.")
        updated = Student(student.student_id, student.name, marks)
        self.students[updated.student_id] = updated
        self.save()
        logging.info("Updated marks for student %s.", updated.student_id)

    def delete_student(self, student_id):
        student_id = str(student_id).strip()
        if student_id not in self.students:
            raise InvalidStudentError("Student ID not found.")
        del self.students[student_id]
        self.save()
        logging.info("Deleted student %s.", student_id)
