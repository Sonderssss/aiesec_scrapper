import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
GRAPHQL_ENDPOINT = "https://gis-api.aiesec.org/graphql"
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

# Country name to MC ID mapping
COUNTRY_MC_IDS = {
    "Argentina": 1585, "Australia": 1589, "Austria": 1590, "Bangladesh": 1591,
    "Belgium": 1592, "Brazil": 1606, "Canada": 1609, "Chile": 1612,
    "China": 1613, "Colombia": 1614, "Costa Rica": 1615, "Czech Republic": 1632,
    "Denmark": 1618, "Ecuador": 1620, "Egypt": 1621, "Finland": 1623,
    "France": 1624, "Germany": 1627, "Ghana": 1628, "Greece": 1629,
    "Hong Kong": 1634, "Hungary": 1635, "India": 1636, "Indonesia": 1637,
    "Ireland": 1813, "Israel": 1639, "Italy": 1640, "Japan": 1641,
    "Kenya": 1617, "South Korea": 1643, "Malaysia": 1645, "Mexico": 1648,
    "Morocco": 1651, "Netherlands": 1654, "New Zealand": 1655, "Nigeria": 1656,
    "Norway": 1657, "Pakistan": 1659, "Panama": 1660, "Peru": 1662,
    "Philippines": 1663, "Poland": 1664, "Portugal": 1665, "Romania": 1666,
    "Russia": 1667, "Singapore": 1670, "South Africa": 1616, "Spain": 1673,
    "Sri Lanka": 1674, "Sweden": 1675, "Switzerland": 1676, "Taiwan": 1677,
    "Thailand": 1678, "Tunisia": 1680, "Turkey": 1681, "Uganda": 1682,
    "Ukraine": 1683, "United Kingdom": 1608, "United States": 1684, "Vietnam": 1686,
}

# Default headers for the fetcher
DEFAULT_HEADERS = {
    "Authorization": ACCESS_TOKEN,
    "Content-Type": "application/json",
    "Referer": "https://aiesec.org/",
    "Origin": "https://aiesec.org",
}


def get_mc_id(country: str) -> int:
    """Get MC ID for a country name (case-insensitive)."""
    for name, mc_id in COUNTRY_MC_IDS.items():
        if name.lower() == country.lower():
            return mc_id
    return None
