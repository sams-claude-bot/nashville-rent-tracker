# Historical Analysis Features

Your Nashville rent tracker now includes comprehensive historical analysis capabilities to track market trends over time.

## Data Preservation

**Monthly Snapshots**: Every month, your data is preserved permanently in `/data/historical/` for trend analysis.

**What's Tracked:**
- Monthly market statistics (avg/median rent, rent per sqft)
- Individual property listings and price changes
- Market velocity (how long properties stay listed)
- New vs removed listings each month
- Property price change history

## Analysis Tools

### 1. Monthly Snapshots
```bash
python3 monthly_snapshot.py        # Create snapshot for current month
python3 monthly_snapshot.py list   # List all historical snapshots
```

### 2. Historical Trends
```bash
python3 historical_analysis.py     # Full multi-month trend analysis
```

**Generates:**
- Month-over-month market trends
- Price volatility analysis
- Best/worst months for renters
- Individual property tracking over time
- Market direction indicators

### 3. Property Change Tracking
```bash
python3 track_property_changes.py  # Compare current vs previous month
```

**Identifies:**
- 🆕 New listings that appeared
- 🚫 Properties no longer available
- 💰 Price changes (increases/decreases)
- 📊 Market inventory changes

## File Structure

```
rent-tracker/
├── data/
│   ├── baseline-YYYY-MM.json          # Current month working data
│   ├── historical/
│   │   ├── snapshot-YYYY-MM.json      # Permanent monthly snapshots
│   │   └── index.json                 # Snapshot catalog
│   └── changes/
│       └── changes-YYYY-MM.json       # Property change logs
├── reports/
│   ├── report-YYYY-MM.md              # Monthly market reports
│   ├── historical-analysis-DATE.md    # Multi-month trend analysis
│   └── changes-MONTH-to-MONTH.md      # Property change reports
```

## Long-term Analysis Capabilities

### Seasonal Patterns
After 12+ months, you'll see:
- Seasonal rent fluctuations
- Best times of year to search
- Cyclical market patterns

### Market Cycles
After 2+ years:
- Multi-year trends
- Economic impact on rental prices
- Long-term neighborhood development effects

### Property Investment Insights
Track individual properties to see:
- Which areas appreciate fastest
- Properties that frequently change prices
- Market stability by location

## Automated Monthly Workflow

1. **Data Collection** (manual browsing)
2. **Add Listings** (`add_listing.py`)
3. **Create Snapshot** (`monthly_snapshot.py`) - preserves data permanently
4. **Current Report** (`generate_report.py`) - this month's market
5. **Historical Analysis** (`historical_analysis.py`) - trends over time
6. **Change Tracking** (`track_property_changes.py`) - what changed

## Research Questions You Can Answer

After collecting 3+ months:
- "Is the market getting more expensive over time?"
- "What's the typical rent range for 3-bedroom houses?"
- "Which properties have been on the market longest?"
- "Are prices more stable in winter vs summer?"

After 6+ months:
- "What's the average time properties stay listed?"
- "Are there seasonal rent patterns I should know about?"
- "How often do landlords adjust prices?"

After 12+ months:
- "What's the annual rent appreciation rate in 37209?"
- "When is the best time of year to search for rentals?"
- "How does 37209 compare to broader Nashville trends?"

## Value for Your Housing Decision

This historical data will help you:
- **Time your move** optimally
- **Negotiate rent** with data-backed market knowledge
- **Identify good deals** vs overpriced properties
- **Predict market direction** for planning
- **Build a case for rent reductions** if market softens

The longer you collect data, the more valuable the insights become!