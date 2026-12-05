
class Book:
    def __init__(self, book_id, title):
        self.book_id = book_id
        self.title = title
        self.issued = False


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    def add_member(self, member):
        self.members.append(member)
        print("Member added successfully!")

    def display_books(self):
        print("\n--- BOOK LIST ---")
        for book in self.books:
            status = "Issued" if book.issued else "Available"
            print(book.book_id, book.title, "-", status)

    def issue_book(self, book_id, member_id):
        for book in self.books:
            if book.book_id == book_id:
                for member in self.members:
                    if member.member_id == member_id:
                        if not book.issued:
                            book.issued = True
                            member.borrowed_books.append(book)
                            print("Book issued successfully!")
                        else:
                            print("Book is already issued!")
                        return
                print("Member not found!")
                return
        print("Book not found!")

    def return_book(self, book_id, member_id):
        for member in self.members:
            if member.member_id == member_id:
                for book in member.borrowed_books:
                    if book.book_id == book_id:
                        book.issued = False
                        member.borrowed_books.remove(book)
                        print("Book returned successfully!")
                        return
                print("This member has not borrowed this book!")
                return
        print("Member not found!")


library = Library()

while True:
    print("\n--- LIBRARY MANAGEMENT MENU ---")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Display Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = input("Enter book ID: ")
        title = input("Enter book title: ")
        library.add_book(Book(book_id, title))

    elif choice == "2":
        member_id = input("Enter member ID: ")
        name = input("Enter member name: ")
        library.add_member(Member(member_id, name))

    elif choice == "3":
        library.display_books()

    elif choice == "4":
        book_id = input("Enter book ID: ")
        member_id = input("Enter member ID: ")
        library.issue_book(book_id, member_id)

    elif choice == "5":
        book_id = input("Enter book ID: ")
        member_id = input("Enter member ID: ")
        library.return_book(book_id, member_id)

    elif choice == "6":
        print("Exiting Library System!")
        break

    else:
        print("Invalid choice!")
