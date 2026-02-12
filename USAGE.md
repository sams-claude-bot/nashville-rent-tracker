# How to Use the Nashville Rent Tracker

## Setup Complete! 🎉

Your rent tracker is now set up with:
- Monthly data collection system
- Automated cron job reminder (1st of every month at 9 AM)
- Report generation tools
- Baseline data structure for 37209 Nashville

## Current Setup
- **Your place:** 5307a Indiana Ave, $3,700/month, 3br+office, 2000 sq ft
- **Target:** Similar 3+bed properties in 37209, $3,200-$4,200 range
- **Data sources:** Zillow, Realtor.com (manual collection for now)

## Weekly + Monthly Workflow

### Weekly Search (Every Friday Evening)

### 1. Quick Market Check
```bash
cd /home/sam/.openclaw/workspace/rent-tracker/scripts
python3 weekly_check.py
```

This gives you a quick market pulse and highlights new opportunities.

### 2. Data Collection (Manual for Now)
Visit these sites to find listings:
- [Zillow 37209 Rentals](https://www.zillow.com/37209-nashville-tn/rentals/)
- [Realtor.com 37209 Rentals](https://www.realtor.com/rentals/Nashville_TN/zip-37209)

Search for:
- All houses/townhomes/duplexes in 37209
- Any bedroom count, any price range
- Note properties with office/den spaces
- Cast a wide net to find hidden gems

### 3. Add New Listings
```bash
python3 add_listing.py
```

Follow the prompts to add each interesting property you find.

## Monthly Deep Analysis (1st of Every Month)

### 1. Create Monthly Snapshot
```bash
python3 monthly_snapshot.py
```

Preserves data permanently for historical analysis.

### 2. Generate Current Report
```bash
python3 generate_report.py
```

Creates a detailed markdown report with market stats and recommendations.

### 3. Historical Analysis
```bash
python3 historical_analysis.py
```

Multi-month trend analysis (needs 2+ months of data).

### 4. Track Property Changes
```bash
python3 track_property_changes.py
```

Identifies new/removed properties and price changes vs previous month.

## Automation Coming Soon
- Browser automation for Zillow scraping
- Automatic data collection 
- Price change alerts
- Market trend analysis

## Files Structure
```
rent-tracker/
├── data/           # Monthly JSON snapshots
├── reports/        # Generated markdown reports  
├── scripts/        # Data collection tools
├── README.md       # Project overview
└── USAGE.md        # This file
```

## Automated Reminders

### Weekly Search (Every Friday 7 PM)
You'll get a weekend reminder to:
1. Browse Zillow/Realtor for ALL house listings in 37209
2. Check quick market pulse with `weekly_check.py`
3. Add interesting properties (any size/price)
4. Use your personal time, not work hours

### Monthly Analysis (1st of Month 10 AM)  
Comprehensive analysis reminder:
1. Create permanent data snapshot
2. Generate detailed market report
3. Run historical trend analysis
4. Track property changes
5. Review long-term market patterns

Both reminders ping you right here in the main session!