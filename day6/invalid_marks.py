class InvalidMarksError(Exception):
    """Raised when marks are outside the range 0 to 100."""
    pass

def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100.")
    print("Valid marks:", marks)

def main():
    try:
        marks = float(input("Enter marks (0-100): "))
        validate_marks(marks)
    except ValueError:
        print("Please enter a number.")
    except InvalidMarksError as error:
        print("InvalidMarksError:", error)

if __name__ == "__main__":
    main()
