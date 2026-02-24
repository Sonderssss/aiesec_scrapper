from scrapper.fetcher import fetch_all_opportunities
from scrapper.parser import parse_opportunities, to_sheet_rows
from scrapper.google_sheets import write_data
from scrapper.utils.validator import validate_country, get_country_suggestions
from scrapper.utils.logger import logger


def main():
    """Main entry point for the AIESEC opportunity scraper."""
    print("\n=== AIESEC Opportunity Scraper ===")
    print("Fetch opportunities and save to Google Sheets\n")
    
    # Get country input from user
    while True:
        country_input = input("Enter country to search for opportunities: ").strip()
        
        if not country_input:
            print("Some suggestions:", ", ".join(get_country_suggestions("", 10)))
            continue
        
        is_valid, result = validate_country(country_input)
        
        if is_valid:
            country = result
            print(f"Searching for opportunities in: {country}")
            break
        else:
            print(f"Error: {result}")
            suggestions = get_country_suggestions(country_input)
            if suggestions:
                print(f"Did you mean: {', '.join(suggestions)}?")
    
    # Fetch opportunities
    logger.info(f"Fetching opportunities for {country}...")
    try:
        raw_opportunities = fetch_all_opportunities(country)
        logger.info(f"Found {len(raw_opportunities)} opportunities")
    except Exception as e:
        logger.error(f"Failed to fetch opportunities: {e}")
        return
    
    if not raw_opportunities:
        print(f"\nNo opportunities found in {country}.")
        return
    
    # Parse opportunities
    logger.info("Parsing opportunity data...")
    parsed = parse_opportunities(raw_opportunities)
    rows = to_sheet_rows(parsed)
    
    # Write to Google Sheets
    logger.info("Writing to Google Sheets...")
    try:
        sheet_url = write_data(rows)
        print(f"\n✓ Successfully saved {len(parsed)} opportunities to Google Sheets!")
        print(f"View your data: {sheet_url}")
    except Exception as e:
        logger.error(f"Failed to write to Google Sheets: {e}")
        print("\nFailed to save to Google Sheets. Check your credentials and sheet permissions.")


if __name__ == "__main__":
    main()
