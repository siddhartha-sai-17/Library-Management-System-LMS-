from supabase_client import sb

def add_book(title, author, category=None, stock=1):
    try:
        resp = sb.table("books").insert({
            "title": title,
            "author": author,
            "category": category,
            "stock": stock
        }).execute()
        return resp.data
    except Exception as e:
        print("Error adding book:", e)

def update_book(book_id, title=None, author=None, category=None, stock=None):
    data = {}
    for k, v in [("title", title), ("author", author), ("category", category), ("stock", stock)]:
        if v is not None: data[k] = v
    if not data: return None
    try:
        resp = sb.table("books").update(data).eq("book_id", book_id).execute()
        return resp.data
    except Exception as e:
        print("Error updating book:", e)

def delete_book(book_id):
    try:
        borrowed = sb.table("borrow_records").select("*").eq("book_id", book_id).is_("return_date", None).execute()
        if borrowed.data:
            print("Cannot delete book; it is currently borrowed.")
            return None
        resp = sb.table("books").delete().eq("book_id", book_id).execute()
        return resp.data
    except Exception as e:
        print("Error deleting book:", e)

def list_books():
    try:
        resp = sb.table("books").select("*").execute()
        return resp.data
    except Exception as e:
        print("Error listing books:", e)

def search_books(keyword):
    try:
        resp = sb.table("books").select("*").or_(
            f"title.ilike.%{keyword}%,author.ilike.%{keyword}%,category.ilike.%{keyword}%"
        ).execute()
        return resp.data
    except Exception as e:
        print("Error searching books:", e)
