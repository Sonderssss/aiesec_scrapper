import requests

def build_query(country: str, page: int = 1, per_page: int = 50) -> str:
    """Build GraphQL query with country filter."""
    """Constructs query string"""
    return """
    query {
      allOpportunity(
        filters: {
          host_lc_country: "%s"
        }
        page: %d
        per_page: %d
      ) {
        data {
          id
          title
          programmes {
            id
            short_name
          }
          host_lc {
            name
            country
          }
          duration
        }
        paging {
          total_items
          total_pages
          current_page
        }
      }
    }
    """ % (country, page, per_page)