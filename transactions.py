from supabase_client import sb
from datetime import datetime

def borrow_book(member_id, book_id):
    try:
        book = sb.table("books").select("*").eq("book_id", book_id).execute().data
        if not book:
            print("Book not found.")
            return
        if book[0]["stock"] < 1:
            print("Book out of stock.")
            return
        sb.table("borrow_records").insert({"member_id": member_id, "book_id": book_id}).execute()
        sb.table("books").update({"stock": book[0]["stock"] - 1}).eq("book_id", book_id).execute()
        print("Book borrowed successfully.")
    except Exception as e:
        print("Error borrowing book:", e)

def return_book(record_id):
    try:
        record = sb.table("borrow_records").select("*").eq("record_id", record_id).execute().data
        if not record:
            print("Borrow record not found.")
            return
        if record[0]["return_date"]:
            print("Book already returned.")
            return
        sb.table("borrow_records").update({"return_date": datetime.now().isoformat()}).eq("record_id", record_id).execute()
        book_id = record[0]["book_id"]
        book = sb.table("books").select("*").eq("book_id", book_id).execute().data[0]
        sb.table("books").update({"stock": book["stock"] + 1}).eq("book_id", book_id).execute()
        print("Book returned successfully.")
    except Exception as e:
        print("Error returning book:", e)
