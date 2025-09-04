
from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")
DATABASE_URL = os.getenv("POSTGRES_URL", "sqlite:///data/db.sqlite3")
DEFAULT_LOCATION = os.getenv("DEFAULT_LOCATION", "")
KLEINANZEIGEN_EMAIL = os.getenv("KLEINANZEIGEN_EMAIL", "")
KLEINANZEIGEN_PASSWORD = os.getenv("KLEINANZEIGEN_PASSWORD", "")
