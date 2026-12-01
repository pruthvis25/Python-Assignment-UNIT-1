"""
Smart Library Management System
Unit 1 - Python Programming Fundamentals and Computational Thinking

A simple console-based, menu-driven application that allows a librarian to:
    1. Add a new book
    2. Display all books
    3. Search for a book
    4. Issue a book
    5. Return a book
    6. Exit the application
"""

# ---------------------------------------------------------------------------
# Global data store
# Each book is represented as a dictionary with the following keys:
#   book_id, title, author, total_copies, available_copies
# ---------------------------------------------------------------------------
library = []

HEADER = f"{'ID':<8}{'Title':<25}{'Author':<20}{'Total':<8}{'Available':<10}"


def find_book(book_id):
    """Return the book record with the given ID, or None if not found."""
    for book in library:
        if book["book_id"].lower() == book_id.lower():
            return book
    return None


def print_book_row(book):
    """Print one book as a formatted table row."""
    print(f"{book['book_id']:<8}{book['title'][:24]:<25}{book['author'][:19]:<20}"
          f"{book['total_copies']:<8}{book['available_copies']:<10}")


def add_book():
    """Add a new book record to the library."""
    print("\n--- Add a New Book ---")
    book_id = input("Enter Book ID: ").strip()
    if not book_id:
        print("Error: Book ID cannot be empty.")
        return
    # Validation: Book ID must be unique
    if find_book(book_id) is not None:
        print(f"Error: A book with ID '{book_id}' already exists.")
        return
    title = input("Enter Book Title: ").strip()
    if not title:
        print("Error: Book title cannot be empty.")
        return
    author = input("Enter Author Name: ").strip()
    try:
        total_copies = int(input("Enter Total Number of Copies: ").strip())
    except ValueError:
        print("Error: Please enter a valid whole number for copies.")
        return
    if total_copies <= 0:
        print("Error: Number of copies must be a positive integer.")
        return
    new_book = {
        "book_id": book_id,
        "title": title,
        "author": author,
        "total_copies": total_copies,
        "available_copies": total_copies,
    }
    library.append(new_book)
    print(f"Book '{title}' added successfully.")


def display_books():
    """Display all books currently stored in the library."""
    print("\n--- Library Book List ---")
    if not library:
        print("No books available in the library.")
        return
    print(HEADER)
    print("-" * 71)
    for book in library:
        print_book_row(book)


def search_book():
    """Search for a book by Book ID (exact) or Title (partial match)."""
    print("\n--- Search a Book ---")
    keyword = input("Enter Book ID or Title to search: ").strip().lower()
    if not keyword:
        print("Error: Search keyword cannot be empty.")
        return
    results = [b for b in library
               if keyword == b["book_id"].lower() or keyword in b["title"].lower()]
    if results:
        print(HEADER)
        print("-" * 71)
        for book in results:
            print_book_row(book)
    else:
        print("No matching book found.")


def issue_book():
    """Issue a book to a student if a copy is available."""
    print("\n--- Issue a Book ---")
    book_id = input("Enter Book ID to issue: ").strip()
    book = find_book(book_id)
    if book is None:
        print("Error: Book ID not found.")
        return
    if book["available_copies"] > 0:
        book["available_copies"] -= 1
        print(f"Book '{book['title']}' issued successfully. "
              f"Available copies now: {book['available_copies']}.")
    else:
        print(f"Sorry, '{book['title']}' is currently out of stock.")


def return_book():
    """Return a previously issued book back to the library."""
    print("\n--- Return a Book ---")
    book_id = input("Enter Book ID to return: ").strip()
    book = find_book(book_id)
    if book is None:
        print("Error: Book ID not found.")
        return
    if book["available_copies"] < book["total_copies"]:
        book["available_copies"] += 1
        print(f"Book '{book['title']}' returned successfully. "
              f"Available copies now: {book['available_copies']}.")
    else:
        print("Error: All copies of this book are already in the library.")


def display_menu():
    """Display the main menu."""
    print("\n===== SMART LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a New Book")
    print("2. Display All Books")
    print("3. Search a Book")
    print("4. Issue a Book")
    print("5. Return a Book")
    print("6. Exit")


def main():
    """Main program loop - the entry point of the application."""
    actions = {
        "1": add_book,
        "2": display_books,
        "3": search_book,
        "4": issue_book,
        "5": return_book,
    }
    while True:
        display_menu()
        try:
            choice = input("Enter your choice (1-6): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting. Goodbye!")
            break
        if choice == "6":
            print("Thank you for using the Smart Library Management System. Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
