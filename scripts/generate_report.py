#!/usr/bin/env python3
"""
Generate monthly rent report for Nashville 37209
"""

import json
import os
from datetime import datetime, date
from pathlib import Path

def generate_report(month=None):
    if not month:
        month = datetime.now().strftime("%Y-%m")
    
    data_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/data")
    report_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/reports")
    report_dir.mkdir(exist_ok=True)
    
    data_file = data_dir / f"baseline-{month}.json"
    
    if not data_file.exists():
        print(f"No data file for {month}")
        return None
    
    with open(data_file) as f:
        data = json.load(f)
    
    # Generate report
    report = []
    report.append(f"# Nashville 37209 Rent Report - {month}")
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append("")
    
    # Current residence comparison
    current = data["current_residence"]
    report.append("## Your Current Situation")
    report.append(f"- **Address**: {current['address']}")
    report.append(f"- **Rent**: ${current['rent']:,}/month")
    report.append(f"- **Size**: {current['bedrooms']}, {current['sqft']:,} sq ft")
    report.append(f"- **Rent/sqft**: ${current['rent']/current['sqft']:.2f}")
    report.append("")
    
    # Market stats
    stats = data["market_stats"]
    if stats.get("total_found"):
        report.append("## Market Overview")
        report.append(f"- **Listings found**: {stats['total_found']}")
        report.append(f"- **Average rent**: ${stats['avg_rent']:,}")
        report.append(f"- **Median rent**: ${stats['median_rent']:,}")
        report.append(f"- **Avg rent/sqft**: ${stats['avg_rent_per_sqft']:.2f}")
        report.append("")
        
        # Comparison to current
        if stats['avg_rent'] > current['rent']:
            diff = stats['avg_rent'] - current['rent']
            report.append(f"💰 **Market is ${diff:,} MORE expensive** than your current rent")
        else:
            diff = current['rent'] - stats['avg_rent']
            report.append(f"💸 **Market is ${diff:,} LESS expensive** than your current rent")
        report.append("")
    
    # Individual listings
    if data["listings"]:
        report.append("## Available Properties")
        report.append("| Address | Rent | Bed/Bath | Sq Ft | $/sqft | Type | Source |")
        report.append("|---------|------|----------|-------|--------|------|--------|")
        
        # Sort by rent per sqft
        sorted_listings = sorted(data["listings"], key=lambda x: x.get("rent_per_sqft", 999))
        
        for listing in sorted_listings:
            bed_bath = f"{listing['bedrooms']}/{listing.get('bathrooms', '?')}"
            report.append(f"| {listing['address'][:30]} | ${listing['rent']:,} | {bed_bath} | {listing['sqft']:,} | ${listing['rent_per_sqft']:.2f} | {listing['property_type']} | {listing['source']} |")
        
        report.append("")
        
        # Recommendations
        report.append("## Recommendations")
        best_value = min(sorted_listings, key=lambda x: x.get("rent_per_sqft", 999))
        report.append(f"**Best value**: {best_value['address']} at ${best_value['rent_per_sqft']:.2f}/sqft")
        
        closest_rent = min(sorted_listings, key=lambda x: abs(x['rent'] - current['rent']))
        report.append(f"**Closest to current rent**: {closest_rent['address']} at ${closest_rent['rent']:,}")
        report.append("")
    
    # Save report
    report_text = "\n".join(report)
    report_file = report_dir / f"report-{month}.md"
    
    with open(report_file, 'w') as f:
        f.write(report_text)
    
    print(f"📊 Report generated: {report_file}")
    return report_text

if __name__ == "__main__":
    import sys
    month = sys.argv[1] if len(sys.argv) > 1 else None
    report = generate_report(month)
    if report:
        print("\n" + "="*60)
        print(report)