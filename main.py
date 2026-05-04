import asyncio
from typing import Dict, List, Any


books_db: Dict[str, Dict[str, str]] = {
    "BK-1042": {
        "title": "Introduction to GIS Systems",
        "author": "Amandus Benjamin Coker",
        "category": "Geospatial Analysis",
        "availability": "Available"
    },
    "BK-2055": {
        "title": "Advanced Python for Data Analysis",
        "author": "Sheik Umar Kanu",
        "category": "Programming",
        "availability": "Available"
    }
}

fines_db: Dict[str, List[Dict[str, Any]]] = {}


async def search_books() -> Dict[str, Any]:
    await asyncio.sleep(1)

    results: List[Dict[str, str]] = []

    for book_id, book in books_db.items():
        results.append({
            "book_id": book_id,
            "title": book["title"],
            "author": book["author"],
            "category": book["category"],
            "availability": book["availability"]
        })

    return {
        "status": "success",
        "results": results
    }


async def borrow_book(user_id: str, book_id: str) -> Dict[str, Any]:
    await asyncio.sleep(1)

    if book_id not in books_db:
        return {
            "status": "error",
            "message": "Book not found."
        }

    if books_db[book_id]["availability"] != "Available":
        return {
            "status": "error",
            "message": "Book is already borrowed."
        }

    books_db[book_id]["availability"] = "Borrowed"

    return {
        "status": "success",
        "message": "Book borrowed successfully.",
        "transaction_details": {
            "user_id": user_id,
            "book_id": book_id,
            "borrow_date": "2026-04-25",
            "due_date": "2026-05-09"
        }
    }


async def return_book(user_id: str, book_id: str, days_overdue: int = 0) -> Dict[str, Any]:
    await asyncio.sleep(1)

    if book_id not in books_db:
        return {
            "status": "error",
            "message": "Book not found."
        }

    books_db[book_id]["availability"] = "Available"

    fine_amount: int = days_overdue * 50

    if days_overdue > 0:
        if user_id not in fines_db:
            fines_db[user_id] = []

        fines_db[user_id].append({
            "book_id": book_id,
            "fine_amount": fine_amount,
            "status": "Unpaid"
        })

        return {
            "status": "success",
            "message": "Book returned late. Fine applied.",
            "return_details": {
                "days_overdue": days_overdue,
                "fine_amount_leones": fine_amount
            }
        }

    return {
        "status": "success",
        "message": "Book returned successfully.",
        "return_details": {
            "days_overdue": 0,
            "fine_amount_leones": 0
        }
    }


async def track_user_fines(user_id: str) -> Dict[str, Any]:
    await asyncio.sleep(1)

    user_fines: List[Dict[str, Any]] = fines_db.get(user_id, [])
    total_fines: int = sum(fine["fine_amount"] for fine in user_fines)

    return {
        "user_id": user_id,
        "total_unpaid_fines_leones": total_fines,
        "overdue_history": user_fines
    }


async def main() -> None:
    print("1. Search for Books")
    print(await search_books())

    print("\n2. Borrow a Book")
    print(await borrow_book("LU-1994", "BK-1042"))

    print("\n3. Return a Book")
    print(await return_book("LU-1994", "BK-1042", days_overdue=3))

    print("\n4. Track User Fines")
    print(await track_user_fines("LU-1994"))


asyncio.run(main()) 