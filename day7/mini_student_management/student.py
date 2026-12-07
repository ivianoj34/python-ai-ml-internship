class InvalidStudentError(Exception):
    """Raised when student details are invalid."""


class Student:
    def __init__(self, student_id, name, marks):
        student_id = str(student_id).strip()
        name = str(name).strip()

        if not student_id:
            raise InvalidStudentError("Student ID cannot be empty.")
        if not name:
            raise InvalidStudentError("Student name cannot be empty.")

        try:
            marks = float(marks)
        except (TypeError, ValueError) as error:
            raise InvalidStudentError("Marks must be a number.") from error

        if not 0 <= marks <= 100:
            raise InvalidStudentError("Marks must be between 0 and 100.")

        self.student_id = student_id
        self.name = name
        self.marks = marks

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "marks": self.marks,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["student_id"], data["name"], data["marks"])
