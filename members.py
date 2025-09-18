from supabase_client import sb

def add_member(name, email):
    try:
        resp = sb.table("members").insert({"name": name, "email": email}).execute()
        return resp.data
    except Exception as e:
        print("Error adding member:", e)

def update_member(member_id, name=None, email=None):
    data = {}
    if name: data["name"] = name
    if email: data["email"] = email
    if not data: return None
    try:
        resp = sb.table("members").update(data).eq("member_id", member_id).execute()
        return resp.data
    except Exception as e:
        print("Error updating member:", e)

def delete_member(member_id):
    try:
        borrowed = sb.table("borrow_records").select("*").eq("member_id", member_id).is_("return_date", None).execute()
        if borrowed.data:
            print("Cannot delete member; they have borrowed books.")
            return None
        resp = sb.table("members").delete().eq("member_id", member_id).execute()
        return resp.data
    except Exception as e:
        print("Error deleting member:", e)

def list_members():
    try:
        resp = sb.table("members").select("*").execute()
        return resp.data
    except Exception as e:
        print("Error listing members:", e)
