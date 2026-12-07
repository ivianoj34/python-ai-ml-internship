import tempfile
import unittest
from pathlib import Path

from manager import StudentManager
from student import InvalidStudentError, Student


class StudentTests(unittest.TestCase):
    def test_student_accepts_valid_marks(self):
        student = Student("S01", "Asha", 85)
        self.assertEqual(student.marks, 85)

    def test_student_rejects_marks_outside_range(self):
        with self.assertRaises(InvalidStudentError):
            Student("S02", "Bala", 101)


class StudentManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "students.json"
        self.manager = StudentManager(self.data_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_find_student(self):
        self.manager.add_student("S01", "Asha", 85)
        student = self.manager.find_student("S01")
        self.assertEqual(student.name, "Asha")

    def test_update_marks(self):
        self.manager.add_student("S02", "Bala", 70)
        self.manager.update_marks("S02", 90)
        self.assertEqual(self.manager.find_student("S02").marks, 90)

    def test_json_persistence(self):
        self.manager.add_student("S03", "Charan", 75)
        reloaded = StudentManager(self.data_file)
        self.assertEqual(reloaded.find_student("S03").name, "Charan")


if __name__ == "__main__":
    unittest.main()
