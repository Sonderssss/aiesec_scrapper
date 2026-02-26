from scrapper.fetcher import fetch_opportunities
from scrapper.config import get_mc_id

countries = ['Kenya', 'India', 'Egypt', 'Brazil', 'Germany']

print("Testing API access for multiple countries:\n")
for country in countries:
    mc_id = get_mc_id(country)
    result = fetch_opportunities(mc_id, per_page=1)
    total = result.get('data', {}).get('allOpportunity', {}).get('paging', {}).get('total_items', 0)
    print(f"  {country} (MC ID: {mc_id}): {total} opportunities")
