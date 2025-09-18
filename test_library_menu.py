# test_library_menu.py
from members import add_member, list_members, update_member, delete_member
from books import add_book, list_books, update_book, delete_book, search_books
from transactions import borrow_book, return_book
from supabase_client import sb

def member_menu():
    while True:
        print("\n--- Members Menu ---")
        print("1. Add member")
        print("2. List members")
        print("3. Update member")
        print("4. Delete member")
        print("0. Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            print(add_member(name, email))
        elif choice == "2":
            print(list_members())
        elif choice == "3":
            member_id = int(input("Member ID to update: "))
            name = input("New name (leave blank to skip): ").strip() or None
            email = input("New email (leave blank to skip): ").strip() or None
            print(update_member(member_id, name, email))
        elif choice == "4":
            member_id = int(input("Member ID to delete: "))
            print(delete_member(member_id))
        elif choice == "0":
            break
        else:
            print("Invalid choice")

def book_menu():
    while True:
        print("\n--- Books Menu ---")
        print("1. Add book")
        print("2. List books")
        print("3. Update book")
        print("4. Delete book")
        print("5. Search books")
        print("0. Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            category = input("Category: ").strip() or None
            stock = int(input("Stock: "))
            print(add_book(title, author, category, stock))
        elif choice == "2":
            print(list_books())
        elif choice == "3":
            book_id = int(input("Book ID to update: "))
            title = input("New title (leave blank to skip): ").strip() or None
            author = input("New author (leave blank to skip): ").strip() or None
            category = input("New category (leave blank to skip): ").strip() or None
            stock_input = input("New stock (leave blank to skip): ").strip()
            stock = int(stock_input) if stock_input else None
            print(update_book(book_id, title, author, category, stock))
        elif choice == "4":
            book_id = int(input("Book ID to delete: "))
            print(delete_book(book_id))
        elif choice == "5":
            keyword = input("Search keyword: ")
            print(search_books(keyword))
        elif choice == "0":
            break
        else:
            print("Invalid choice")

def transaction_menu():
    while True:
        print("\n--- Transactions Menu ---")
        print("1. Borrow book")
        print("2. Return book")
        print("0. Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            member_id = int(input("Member ID: "))
            book_id = int(input("Book ID: "))
            borrow_book(member_id, book_id)
        elif choice == "2":
            record_id = int(input("Borrow Record ID: "))
            return_book(record_id)
        elif choice == "0":
            break
        else:
            print("Invalid choice")

def main_menu():
    while True:
        print("\n=== Library Test Menu ===")
        print("1. Members")
        print("2. Books")
        print("3. Transactions")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            member_menu()
        elif choice == "2":
            book_menu()
        elif choice == "3":
            transaction_menu()
        elif choice == "0":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu()
    print("Exiting Library Test Menu.")
