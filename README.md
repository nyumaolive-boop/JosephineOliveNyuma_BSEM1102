# Limkokwing Library Async System

## Description
This project is a simple Python library management system. It does not use any web framework such as FastAPI. It uses `asyncio` and type annotations to simulate asynchronous library operations.

The system can:
- Search for books
- Borrow a book
- Return a book
- Track user fines

## Technologies Used
- Python
- asyncio
- Type annotations
- In-memory dictionary database

## Files
- `main.py` - Main Python program containing the library system logic.

## How to Run the Program

Open the terminal in the project folder and run:

```bash
python main.py
```

## Features

### 1. Search for Books
Displays all books stored in the mock database.

### 2. Borrow a Book
Allows a user to borrow a book if it is available.

### 3. Return a Book
Allows a user to return a borrowed book. If the book is returned late, a fine is applied.

### 4. Track User Fines
Displays the total unpaid fines and overdue history for a user.

## Example Output

```text
1. Search for Books
{'status': 'success', 'results': [...]}

2. Borrow a Book
{'status': 'success', 'message': 'Book borrowed successfully.', ...}

3. Return a Book
{'status': 'success', 'message': 'Book returned late. Fine applied.', ...}

4. Track User Fines
{'user_id': 'LU-1994', 'total_unpaid_fines_leones': 150, ...}
```

## Important Note
This project does not use FastAPI or any web framework. It is written using pure Python with `asyncio` and type annotations, as required.