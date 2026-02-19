import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
GRAPHQL_ENDPOINT = os.getenv("AIESEC_URL")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

# Google Sheets Configuration
GOOGLE_CREDENTIALS_PATH = os.getenv("GOOGLE_CREDENTIALS_PATH")
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")  # Optional: existing sheet ID

# Programme type mappings
PROGRAMME_TYPES = {
    7: "Global Volunteer",
    8: "Global Talent",
    9: "Global Classroom",
}

# Default headers for the fetcher
DEFAULT_HEADERS = {
    "Authorization": ACCESS_TOKEN,
    "Content-Type": "application/json",
    "Referer": "https://aiesec.org/",
    "Origin": "https://aiesec.org",
}