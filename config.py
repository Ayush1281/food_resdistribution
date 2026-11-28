import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")

DEFAULT_CITY_LAT = float(os.getenv("DEFAULT_CITY_LAT", "3.1390"))
DEFAULT_CITY_LON = float(os.getenv("DEFAULT_CITY_LON", "101.6869"))
