from scrapper.config import PROGRAMME_TYPES


def get_programme_name(programmes: list) -> str:
    """Extract programme type name from programmes list."""
    if not programmes:
        return "Unknown"
    
    for prog in programmes:
        prog_id = prog.get("id")
        if prog_id and int(prog_id) in PROGRAMME_TYPES:
            return PROGRAMME_TYPES[int(prog_id)]
        
        # Fallback to short_name if ID not in mapping
        short_name = prog.get("short_name", "")
        if short_name:
            return short_name
    
    return "Unknown"


def parse_opportunity(opportunity: dict) -> dict:
    """Parse a single opportunity into clean format."""
    host_lc = opportunity.get("host_lc") or {}
    
    return {
        "name": opportunity.get("title", "Untitled"),
        "country": host_lc.get("country", "Unknown"),
        "duration": opportunity.get("duration", "N/A"),
        "type": get_programme_name(opportunity.get("programmes", [])),
    }


def parse_opportunities(opportunities: list) -> list:
    """Parse list of opportunities into clean format for Google Sheets."""
    return [parse_opportunity(opp) for opp in opportunities]


def to_sheet_rows(parsed_opportunities: list) -> list:
    """Convert parsed opportunities to rows for Google Sheets."""
    headers = ["Name", "Country", "Duration", "Type"]
    rows = [headers]
    
    for opp in parsed_opportunities:
        rows.append([
            opp["name"],
            opp["country"],
            str(opp["duration"]),
            opp["type"],
        ])
    
    return rows