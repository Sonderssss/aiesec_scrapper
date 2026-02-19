import os
from dotenv import load_dotenv
import gspread
from google.oauth2.service_account import Credentials

load_dotenv()

scopes = [
    "https://www.googleapis.com/auth/spreadsheets"
]

creds = Credentials.from_service_account_file("credentials.json", scopes=scopes)


client = gspread.authorize(creds)

sheet_id = os.getenv("SPREADSHEET_ID")

sheet = client.open_by_key(sheet_id)

value_list = sheet.sheet1.row_values(1)
print(value_list)