from members import add_member, list_members
from books import add_book, list_books, search_books
from transactions import borrow_book, return_book

def main_menu():
    print("\nLibrary Management System")
    print("1. Add member")
    print("2. List members")
    print("3. Add book")
    print("4. List books")
    print("5. Search books")
    print("6. Borrow book")
    print("7. Return book")
    print("0. Exit")

if __name__ == "__main__":
    while True:
        main_menu()
        choice = input("Choose option: ").strip()
        if choice == "1":
            name = input("Member name: ")
            email = input("Member email: ")
            print(add_member(name, email))
        elif choice == "2":
            print(list_members())
        elif choice == "3":
            title = input("Book title: ")
            author = input("Author: ")
            category = input("Category: ")
            stock = int(input("Stock: "))
            print(add_book(title, author, category, stock))
        elif choice == "4":
            print(list_books())
        elif choice == "5":
            keyword = input("Search keyword: ")
            print(search_books(keyword))
        elif choice == "6":
            member_id = int(input("Member ID: "))
            book_id = int(input("Book ID: "))
            borrow_book(member_id, book_id)
        elif choice == "7":
            record_id = int(input("Borrow Record ID: "))
            return_book(record_id)
        elif choice == "0":
            break
        else:
            print("Invalid choice")
