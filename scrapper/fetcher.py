import requests
from scrapper.config import GRAPHQL_ENDPOINT, DEFAULT_HEADERS, get_mc_id


def build_query(mc_id: int, page: int = 1, per_page: int = 50) -> str:
    """Build GraphQL query with MC ID filter."""
    return f"""
    query {{
      allOpportunity(
        filters: {{ home_mcs: [{mc_id}] }}
        page: {page}
        per_page: {per_page}
      ) {{
        data {{
          id
          title
          programmes {{
            id
            short_name
          }}
          host_lc {{
            name
            country
          }}
          duration
        }}
        paging {{
          total_items
          total_pages
          current_page
        }}
      }}
    }}
    """

def fetch_opportunities(mc_id: int, page: int = 1, per_page: int = 50) -> dict:
    """Fetch opportunities for a given MC ID."""
    query = build_query(mc_id, page, per_page)
    
    response = requests.post(
        GRAPHQL_ENDPOINT,
        json={"query": query},
        headers=DEFAULT_HEADERS
    )
    
    response.raise_for_status()
    return response.json()


def fetch_all_opportunities(country: str, per_page: int = 50) -> list:
    """Fetch all opportunities for a country with pagination."""
    mc_id = get_mc_id(country)
    if not mc_id:
        raise ValueError(f"Unknown country: {country}")
    
    all_opportunities = []
    page = 1
    
    while True:
        result = fetch_opportunities(mc_id, page, per_page)
        data = result.get("data", {}).get("allOpportunity", {})
        
        opportunities = data.get("data", [])
        all_opportunities.extend(opportunities)
        
        paging = data.get("paging", {})
        total_pages = paging.get("total_pages", 1)
        
        if page >= total_pages:
            break
        
        page += 1
    
    return all_opportunities
