# test_library.py
from members import add_member, list_members, update_member, delete_member
from books import add_book, list_books, update_book, delete_book, search_books
from transactions import borrow_book, return_book

print("\n--- Testing Members ---")
# Add members
m1 = add_member("Alice", "alice@example.com")
print("Added member:", m1)
m2 = add_member("Bob", "bob@example.com")
print("Added member:", m2)

# List members
members = list_members()
print("All members:", members)

# Update a member
if members:
    member_id = members[0]["member_id"]
    updated = update_member(member_id, name="Alice Smith")
    print(f"Updated member ID {member_id}:", updated)

print("\n--- Testing Books ---")
# Add books
b1 = add_book("Python 101", "John Doe", "Programming", 3)
print("Added book:", b1)
b2 = add_book("Data Structures", "Jane Roe", "CS", 2)
print("Added book:", b2)

# List books
books = list_books()
print("All books:", books)

# Update a book
if books:
    book_id = books[0]["book_id"]
    updated_book = update_book(book_id, stock=5)
    print(f"Updated book ID {book_id}:", updated_book)

# Search books
search_result = search_books("Python")
print("Search result for 'Python':", search_result)

print("\n--- Testing Borrow/Return ---")
# Borrow book
borrow_book(member_id=members[0]["member_id"], book_id=books[0]["book_id"])

# Check books after borrow
books_after_borrow = list_books()
print("Books after borrowing:", books_after_borrow)

# Get borrow record ID
from supabase_client import sb
records = sb.table("borrow_records").select("*").eq("member_id", members[0]["member_id"]).eq("book_id", books[0]["book_id"]).execute().data
record_id = records[0]["record_id"] if records else None

# Return book
if record_id:
    return_book(record_id)
    print("Returned book ID:", books[0]["book_id"])

# Check books after return
books_after_return = list_books()
print("Books after returning:", books_after_return)

print("\n--- Testing Delete Operations ---")
# Delete member (should succeed if no borrowed books)
deleted_member = delete_member(members[1]["member_id"])
print(f"Deleted member ID {members[1]['member_id']}:", deleted_member)

# Delete book (should succeed if not borrowed)
deleted_book = delete_book(b2[0]["book_id"])
print(f"Deleted book ID {b2[0]['book_id']}:", deleted_book)

print("\n--- Test Complete ---")
