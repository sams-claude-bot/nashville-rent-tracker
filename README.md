# Nashville 37209 Rent Tracker

Automated monitoring of rental prices in zip code 37209 for Sam's housing research.

## Current Situation
- **Address:** 5307a Indiana Ave 37209
- **Rent:** $3,700/month
- **Size:** 3 bedrooms + office, 2000 sq ft
- **Type:** House

## Search Criteria
- **Location:** 37209 Nashville, TN  
- **Bedrooms:** Any (1-5+ bedrooms)
- **Square Footage:** Any size
- **Rent Range:** Any price (cast wide net)
- **Property Types:** Houses, townhomes, duplexes
- **Focus:** Look for properties with office/den spaces when available

## Data Collection
- **Monthly snapshots** of available rentals
- **Price trend analysis** 
- **Market velocity** (how long listings stay active)
- **Comparative analysis** vs current residence

## Files
- `data/` - Monthly snapshots in JSON format
- `reports/` - Generated monthly trend reports
- `scripts/` - Automation scripts for data collection
- `analysis/` - Trend analysis and insights

## Automation Plan
1. Browser automation to scrape Zillow/Realtor
2. Cron job for monthly data collection
3. Automated report generation
4. Telegram delivery of monthly summaries

## Next Steps
- Fix browser automation for Zillow scraping
- Populate baseline data manually if needed
- Set up cron job for monthly collection
- Create report template