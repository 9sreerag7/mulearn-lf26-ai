
import json
from datetime import date, timedelta
from pathlib import Path

# FILE PATHS
BOOKS_FILE = Path("books.json")
RECORDS_FILE = Path("borrowing_records.txt")

# BORROWING PERIOD
BORROW_DAYS = 14


# STEP 1: LOAD BOOK DATA
def load_books():
    if BOOKS_FILE.exists():
        with open(BOOKS_FILE, "r") as file:
            return json.load(file)

    return []


# SAVE BOOK DATA
def save_books(books):
    with open(BOOKS_FILE, "w") as file:
        json.dump(books, file, indent=4)


# STEP 2: ADD A NEW BOOK
def add_book(books):
    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Book ID cannot be empty.")
        return

    if any(book["book_id"] == book_id for book in books):
        print("A book with this ID already exists.")
        return

    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()

    if not title or not author:
        print("Title and author cannot be empty.")
        return

    book = {
        "book_id": book_id,
        "title": title,
        "author": author,
        "available": True,
        "borrower": None,
        "borrow_date": None,
        "due_date": None
    }

    books.append(book)
    save_books(books)

    print("Book added successfully!")


# STEP 3: SEARCH FOR BOOKS
def search_books(books):
    keyword = input("Enter book title or author: ").strip().lower()

    if not keyword:
        print("Please enter a search term.")
        return

    results = [
        book for book in books
        if keyword in book["title"].lower()
        or keyword in book["author"].lower()
    ]

    if not results:
        print("No matching books found.")
        return

    print("\n----- SEARCH RESULTS -----")

    for book in results:
        status = "Available" if book["available"] else "Borrowed"

        print(
            f"ID: {book['book_id']} | "
            f"Title: {book['title']} | "
            f"Author: {book['author']} | "
            f"Status: {status}"
        )


# STEP 4: SAVE BORROWING ACTIVITY
def save_record(action, book, borrower, activity_date, due_date=None):
    with open(RECORDS_FILE, "a") as file:
        file.write("\n-----------------------------\n")
        file.write(f"Action: {action}\n")
        file.write(f"Book ID: {book['book_id']}\n")
        file.write(f"Book Title: {book['title']}\n")
        file.write(f"Borrower: {borrower}\n")
        file.write(f"Date: {activity_date}\n")

        if due_date:
            file.write(f"Due Date: {due_date}\n")


# STEP 5: BORROW A BOOK
def borrow_book(books):
    book_id = input("Enter Book ID to borrow: ").strip()

    book = next(
        (b for b in books if b["book_id"] == book_id),
        None
    )

    if book is None:
        print("Book not found.")
        return

    if not book["available"]:
        print(
            f"Sorry! This book is already borrowed by "
            f"{book['borrower']}."
        )
        return

    borrower = input("Enter Borrower Name: ").strip()

    if not borrower:
        print("Borrower name cannot be empty.")
        return

    borrow_date = date.today()
    due_date = borrow_date + timedelta(days=BORROW_DAYS)

    book["available"] = False
    book["borrower"] = borrower
    book["borrow_date"] = borrow_date.isoformat()
    book["due_date"] = due_date.isoformat()

    save_books(books)

    save_record(
        "BORROWED",
        book,
        borrower,
        borrow_date.isoformat(),
        due_date.isoformat()
    )

    print("\nBook borrowed successfully!")
    print(f"Borrow Date: {borrow_date}")
    print(f"Due Date: {due_date}")


# STEP 6: RETURN A BOOK
def return_book(books):
    book_id = input("Enter Book ID to return: ").strip()

    book = next(
        (b for b in books if b["book_id"] == book_id),
        None
    )

    if book is None:
        print("Book not found.")
        return

    if book["available"]:
        print("This book has not been borrowed.")
        return

    borrower = book["borrower"]
    due_date = date.fromisoformat(book["due_date"])
    return_date = date.today()

    if return_date > due_date:
        overdue_days = (return_date - due_date).days
        print(f"Book returned {overdue_days} day(s) late.")
    else:
        print("Book returned on time.")

    save_record(
        "RETURNED",
        book,
        borrower,
        return_date.isoformat()
    )

    book["available"] = True
    book["borrower"] = None
    book["borrow_date"] = None
    book["due_date"] = None

    save_books(books)

    print("Book returned successfully!")


# STEP 7: IDENTIFY OVERDUE BOOKS
def check_overdue_books(books):
    today = date.today()
    overdue_books = []

    print("\n----- OVERDUE BOOKS -----")

    for book in books:
        if not book["available"]:
            due_date = date.fromisoformat(book["due_date"])

            if today > due_date:
                overdue_days = (today - due_date).days

                overdue_books.append(book)

                print(f"Book: {book['title']}")
                print(f"Borrower: {book['borrower']}")
                print(f"Due Date: {due_date}")
                print(f"Overdue By: {overdue_days} days")
                print("-------------------------")

    if not overdue_books:
        print("No overdue books!")

    return overdue_books


# STEP 8: LIBRARY SUMMARY
def library_summary(books):
    total_books = len(books)

    available_books = sum(
        1 for book in books if book["available"]
    )

    borrowed_books = total_books - available_books

    print("\n===== LIBRARY SUMMARY =====")
    print(f"Total Books: {total_books}")
    print(f"Available Books: {available_books}")
    print(f"Borrowed Books: {borrowed_books}")
    print(f"Overdue Books: {len(check_overdue_books(books))}")


# STEP 9: DISPLAY ALL BOOKS
def display_books(books):
    print("\n===== ALL LIBRARY BOOKS =====")

    if not books:
        print("Library is empty.")
        return

    for book in books:
        status = "Available" if book["available"] else "Borrowed"

        print(
            f"\nID: {book['book_id']}\n"
            f"Title: {book['title']}\n"
            f"Author: {book['author']}\n"
            f"Status: {status}"
        )

        if not book["available"]:
            print(f"Borrower: {book['borrower']}")
            print(f"Due Date: {book['due_date']}")


# STEP 10: MAIN MENU
def main():
    books = load_books()

    while True:
        print("\n==============================")
        print("   MINI LIBRARY MANAGEMENT")
        print("==============================")
        print("1. Add a Book")
        print("2. Search for a Book")
        print("3. Borrow a Book")
        print("4. Return a Book")
        print("5. Display All Books")
        print("6. Check Overdue Books")
        print("7. Library Summary")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_book(books)

        elif choice == "2":
            search_books(books)

        elif choice == "3":
            borrow_book(books)

        elif choice == "4":
            return_book(books)

        elif choice == "5":
            display_books(books)

        elif choice == "6":
            check_overdue_books(books)

        elif choice == "7":
            library_summary(books)

        elif choice == "8":
            save_books(books)
            print("Thank you for using the Library System!")
            break

        else:
            print("Invalid choice! Please select 1-8.")


# PROGRAM EXECUTION
if __name__ == "__main__":
    main()
