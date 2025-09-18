from supabase_client import sb

def overdue_books():
    try:
        resp = sb.table("borrow_records").select("*").is_("return_date", None).execute()
        return resp.data
    except Exception as e:
        print("Error fetching overdue books:", e)
