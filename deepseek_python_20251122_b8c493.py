import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "your-google-api-key-here")
GEMINI_MODEL = "gemini-2.0-flash-exp"
APP_NAME = "Climate Action Super System"
DEBUG_MODE = True