# Common country names that AIESEC operates in
VALID_COUNTRIES = [
    "Argentina", "Australia", "Austria", "Bangladesh", "Belgium", "Brazil",
    "Canada", "Chile", "China", "Colombia", "Costa Rica", "Czech Republic",
    "Denmark", "Ecuador", "Egypt", "Finland", "France", "Germany", "Ghana",
    "Greece", "Hong Kong", "Hungary", "India", "Indonesia", "Ireland",
    "Israel", "Italy", "Japan", "Kenya", "South Korea", "Malaysia", "Mexico",
    "Morocco", "Netherlands", "New Zealand", "Nigeria", "Norway", "Pakistan",
    "Panama", "Peru", "Philippines", "Poland", "Portugal", "Romania",
    "Russia", "Singapore", "South Africa", "Spain", "Sri Lanka", "Sweden",
    "Switzerland", "Taiwan", "Thailand", "Tunisia", "Turkey", "Uganda",
    "Ukraine", "United Kingdom", "United States", "Vietnam"
]


def validate_country(country: str) -> tuple[bool, str]:
    """Validate country input. Returns (is_valid, normalized_country or error)."""
    if not country or not country.strip():
        return False, "Country cannot be empty"
    
    country = country.strip()
    
    # Check for exact match (case-insensitive)
    for valid_country in VALID_COUNTRIES:
        if country.lower() == valid_country.lower():
            return True, valid_country
    
    # Check for partial match
    matches = [c for c in VALID_COUNTRIES if country.lower() in c.lower()]
    if len(matches) == 1:
        return True, matches[0]
    elif len(matches) > 1:
        return False, f"Multiple matches found: {', '.join(matches)}. Please be more specific."
    
    return False, f"Country '{country}' not found. Please check the spelling."


def get_country_suggestions(partial: str, limit: int = 5) -> list:
    """Get country suggestions based on partial input."""
    if not partial:
        return VALID_COUNTRIES[:limit]
    
    partial = partial.lower()
    matches = [c for c in VALID_COUNTRIES if partial in c.lower()]
    return matches[:limit]