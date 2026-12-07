def matching_lines(filename, keyword):
    """Yield matching lines one at a time instead of loading the whole file."""
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if keyword.lower() in line.lower():
                yield line.rstrip("\n")


def main():
    filename = input("Enter file name: ")
    keyword = input("Enter text to search: ")

    try:
        found = False
        for line_number, line in enumerate(matching_lines(filename, keyword), 1):
            print(line)
            found = True

        if not found:
            print("No matching lines found.")
    except FileNotFoundError:
        print("File not found. Check the file name and try again.")
    except OSError as error:
        print("Could not read the file:", error)


if __name__ == "__main__":
    main()
