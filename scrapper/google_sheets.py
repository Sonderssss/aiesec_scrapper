import os
from dotenv import load_dotenv
import gspread
from google.oauth2.service_account import Credentials
from scrapper.config import GOOGLE_CREDENTIALS_PATH, SPREADSHEET_ID

load_dotenv()

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)

client = gspread.authorize(creds)

sheet_id = os.getenv("SPREADSHEET_ID")

def get_client() -> gspread.Client:
    """Authenticate and return Google Sheets client."""
    creds = Credentials.from_service_account_file(
        GOOGLE_CREDENTIALS_PATH,
        scopes=SCOPES
    )
    return gspread.authorize(creds)


def create_spreadsheet(title: str) -> gspread.Spreadsheet:
    """Create a new spreadsheet and return it."""
    client = get_client()
    spreadsheet = client.create(title)
    return spreadsheet


def open_spreadsheet(spreadsheet_id: str = None) -> gspread.Spreadsheet:
    """Open an existing spreadsheet by ID."""
    client = get_client()
    sheet_id = spreadsheet_id or SPREADSHEET_ID
    return client.open_by_key(sheet_id)


def write_data(rows: list, spreadsheet_id: str = None, worksheet_name: str = "Sheet1") -> str:
    """Write data to a spreadsheet. Returns the spreadsheet URL."""
    spreadsheet = open_spreadsheet(spreadsheet_id)
    
    # Get or create worksheet
    try:
        worksheet = spreadsheet.worksheet(worksheet_name)
    except gspread.WorksheetNotFound:
        worksheet = spreadsheet.add_worksheet(title=worksheet_name, rows=len(rows), cols=4)
    
    # Clear existing data and write new data
    worksheet.clear()
    worksheet.update(rows, "A1")
    
    return spreadsheet.url


def append_rows(rows: list, spreadsheet_id: str = None, worksheet_name: str = "Sheet1") -> str:
    """Append rows to existing data in spreadsheet."""
    spreadsheet = open_spreadsheet(spreadsheet_id)
    worksheet = spreadsheet.worksheet(worksheet_name)
    
    for row in rows:
        worksheet.append_row(row)
    
    return spreadsheet.url

sheet = client.open_by_key(sheet_id)

value_list = sheet.sheet1.row_values(1)
print(value_list)