# Mini Library Management System ⭐

A command-line-based library management application developed using Python as part of the LF 2026 challenge.

## Features

- Add new books to the library.
- Search books by title or author.
- Borrow available books.
- Return borrowed books.
- Track borrower information.
- Automatically calculate due dates (14-day borrowing period).
- Identify overdue books.
- Generate a library summary.
- Save book information using JSON.
- Maintain borrowing and return records in a text file.

## Technologies Used

- Python
- Lists and Dictionaries
- Functions
- Conditional Statements
- Loops
- JSON File Handling
- Text File Handling
- Datetime Module

## Project Structure

- `library_management.py` – Main application.
- `books.json` – Sample book data and saved availability information.
- `borrowing_records.txt` – Borrowing and return activity log.
- `obstacle_log.md` – Development obstacles and solutions.

## How to Run

1. Clone this repository.
2. Open the project folder in VS Code.
3. Run:

```bash
python library_management.py
```

4. Select an option from the command-line menu.

## Borrowing Policy

- Each book can only be borrowed by one person at a time.
- The borrowing period is 14 days.
- Overdue books are identified using the current date.
- Returned books become available for borrowing again.

## Challenge

LF 2026 – Library Management: Books & Borrowers
