import os
from dotenv import load_dotenv
from postgrest import SyncPostgrestClient

# Load environment variables (Supabase URL and API Key) from .env file
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_API_KEY")

# Set up the Supabase PostgREST base URL and authorization headers
url = f"{SUPABASE_URL}/rest/v1" if SUPABASE_URL else ""
headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}"
} if SUPABASE_KEY else {}


def supabase_client():
    """
    Initializes and returns a synchronous PostgREST client for database operations.
    
    Returns:
        SyncPostgrestClient or None: Returns the initialized client or None on failure.
    """
    global url, headers
    try:
        # Create a connection using the URL and authentication headers
        return SyncPostgrestClient(url, headers=headers)
    except Exception as e:
        print("Error al conectar a Supabase:", e)
        return None