cat > library.py << EOL
import json
import os

BOOKS_FILE = "books.json"

def load_books():
    if not os.path.exists(BOOKS_FILE):
        return []
    with open(BOOKS_FILE, "r") as f:
        return json.load(f)

def save_books(books):
    with open(BOOKS_FILE, "w") as f:
        json.dump(books, f, indent=4)

def list_books(books):
    if not books:
        print("No books in library yet.")
        return
    print("\\nLibrary:")
    for i, book in enumerate(books, start=1):
        print(f"{i}. {book['title']} by {book['author']} (Category: {book['category']})")
    print()

def add_book(books):
    title = input("Book Title: ")
    author = input("Author: ")
    category = input("Category: ")
    books.append({"title": title, "author": author, "category": category})
    save_books(books)
    print(f"Added '{title}'!\\n")

def main():
    books = load_books()
    while True:
        print("1. List Books")
        print("2. Add Book")
        print("3. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            list_books(books)
        elif choice == "2":
            add_book(books)
        elif choice == "3":
            break
        else:
            print("Invalid option. Try again.\\n")

if __name__ == "__main__":
    main()
EOL
