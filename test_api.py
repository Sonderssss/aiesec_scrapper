import requests
import json
from scrapper.config import GRAPHQL_ENDPOINT, DEFAULT_HEADERS

# Test filter with Kenya MC ID (1617)
query = '''
query {
  allOpportunity(
    filters: { home_mcs: [1617] }
    per_page: 5
  ) {
    data {
      title
      host_lc {
        country
      }
    }
    paging {
      total_items
    }
  }
}
'''
response = requests.post(GRAPHQL_ENDPOINT, json={'query': query}, headers=DEFAULT_HEADERS)
data = response.json()
print("Kenya opportunities:")
print(f"Total: {data.get('data', {}).get('allOpportunity', {}).get('paging', {}).get('total_items', 0)}")
for opp in data.get('data', {}).get('allOpportunity', {}).get('data', []):
    print(f"  - {opp.get('title')}")
