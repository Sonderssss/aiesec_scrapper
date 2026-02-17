import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Load the token from .env
token = os.getenv("ACCESS_TOKEN")

# GraphQL endpoint
url = "https://gis-api.aiesec.org/graphql"

# GraphQL query to search opportunities
query = """
query {
  allOpportunity(
    per_page: 10
  ) {
    data {
      id
      title
      programmes {
        short_name
      }
      host_lc {
        name
      }
    }
    paging {
      total_items
    }
  }
}
"""

headers = {
    "Authorization": token,
    "Content-Type": "application/json",
    "Referer": "https://aiesec.org/",
    "Origin": "https://aiesec.org",
}

# Make the request
response = requests.post(url, json={"query": query}, headers=headers)

# Check result
print(f"Status: {response.status_code}")
print(response.json())
