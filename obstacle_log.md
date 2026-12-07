# Obstacle Log – Mini Library Management System

### 1. Managing Book Information
**Obstacle:** Maintaining book details and their availability status.

**Solution:** Used dictionaries to store individual book information and a list to manage the complete collection.

### 2. Preventing Duplicate Books
**Obstacle:** Adding multiple books with the same Book ID.

**Solution:** Added a validation condition to check existing IDs before adding a new book.

### 3. Handling Unavailable Books
**Obstacle:** Preventing users from borrowing books that are already checked out.

**Solution:** Checked the availability status before allowing a borrowing operation.

### 4. Tracking Borrowers
**Obstacle:** Keeping track of who borrowed each book.

**Solution:** Added borrower name, borrowing date, and due date fields to each book dictionary.

### 5. Identifying Overdue Books
**Obstacle:** Calculating whether a borrowed book has passed its return deadline.

**Solution:** Used Python's datetime functionality to compare the current date with the book's due date.

### 6. Managing Book Returns
**Obstacle:** Updating book availability and preserving previous lending activity.

**Solution:** Updated the book's status after a return and recorded the return activity in a text file.

### 7. Data Persistence
**Obstacle:** Book information would otherwise be lost when the program closes.

**Solution:** Used JSON file handling to save and reload book information between program executions.

### 8. Invalid User Inputs
**Obstacle:** Users might enter incorrect menu choices, book IDs, or empty borrower names.

**Solution:** Added conditional checks and clear error messages to handle invalid inputs gracefully.
