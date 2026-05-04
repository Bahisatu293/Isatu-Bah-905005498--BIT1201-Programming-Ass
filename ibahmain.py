import asyncio
from typing import List, Dict


class Library:
    def __init__(self):
        self.books: List[Dict] = []
        self.lock = asyncio.Lock()
        self.next_id = 1

    async def add_book(self, title: str, author: str, genre: str) -> str:
        if not title.strip() or not author.strip() or not genre.strip():
            return "Invalid input: Fields cannot be empty"

        async with self.lock:
            book = {
                "id": self.next_id,
                "title": title,
                "author": author,
                "genre": genre,
                "available": True
            }
            self.books.append(book)
            self.next_id += 1

        return f"Book added successfully: {title}"

    async def view_books(self) -> List[Dict]:
        return self.books

    async def borrow_book(self, book_id: int) -> str:
        async with self.lock:
            for book in self.books:
                if book["id"] == book_id:
                    if book["available"]:
                        book["available"] = False
                        return f"You borrowed: {book['title']}"
                    return "Book is already borrowed"
            return "Book ID not found"

    async def return_book(self, book_id: int) -> str:
        async with self.lock:
            for book in self.books:
                if book["id"] == book_id:
                    if not book["available"]:
                        book["available"] = True
                        return f"You returned: {book['title']}"
                    return "Book was not borrowed"
            return "Book ID not found"

    async def search_books(self, keyword: str) -> List[Dict]:
        return [b for b in self.books if keyword.lower() in b["title"].lower()]


async def display_books(books: List[Dict]):
    if not books:
        print("No books available\n")
        return

    for book in books:
        status = "Available" if book["available"] else "Borrowed"
        print(f"ID: {book['id']} | {book['title']} | {book['author']} | {book['genre']} | {status}")
    print()


async def main():
    library = Library()

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Select option: ").strip()

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            genre = input("Enter genre: ")

            result = await library.add_book(title, author, genre)
            print(result)

        elif choice == "2":
            books = await library.view_books()
            await display_books(books)

        elif choice == "3":
            keyword = input("Enter search keyword: ")
            results = await library.search_books(keyword)
            await display_books(results)

        elif choice == "4":
            try:
                book_id = int(input("Enter book ID to borrow: "))
                result = await library.borrow_book(book_id)
                print(result)
            except ValueError:
                print("Invalid input: Please enter a number")

        elif choice == "5":
            try:
                book_id = int(input("Enter book ID to return: "))
                result = await library.return_book(book_id)
                print(result)
            except ValueError:
                print("Invalid input: Please enter a number")

        elif choice == "6":
            print("Exiting system...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    asyncio.run(main())