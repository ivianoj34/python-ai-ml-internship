import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def divide(first, second):
    try:
        result = first / second
        logging.info("Division completed successfully.")
        return result
    except ZeroDivisionError:
        logging.exception("Attempted to divide by zero.")
        return None

def main():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        answer = divide(a, b)
        if answer is not None:
            print("Result:", answer)
        else:
            print("Cannot divide by zero. See app.log for details.")
    except ValueError:
        logging.exception("Invalid number entered.")
        print("Please enter valid numbers.")

if __name__ == "__main__":
    main()
