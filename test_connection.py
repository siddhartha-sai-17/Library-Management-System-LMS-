from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
sb = create_client(SUPABASE_URL, SUPABASE_KEY)

try:
    data = sb.table("members").select("*").limit(1).execute()
    print("Connection OK!", data.data)
except Exception as e:
    print("Connection failed:", e)
