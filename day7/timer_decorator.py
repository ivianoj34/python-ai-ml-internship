import time
from functools import wraps


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f} seconds")
        return result

    return wrapper


@timer
def calculate_sum(limit):
    return sum(range(limit))


@timer
def print_message(message):
    print(message)


if __name__ == "__main__":
    print("Sum:", calculate_sum(1_000_000))
    print_message("Timer decorator applied to the second function.")
