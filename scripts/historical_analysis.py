#!/usr/bin/env python3
"""
Historical analysis for Nashville 37209 rent tracker
Analyzes trends across multiple months of data
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path
import statistics

def load_all_data():
    """Load all monthly data files"""
    data_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/data")
    all_data = {}
    
    for file_path in sorted(data_dir.glob("baseline-*.json")):
        month = file_path.stem.replace("baseline-", "")
        with open(file_path) as f:
            all_data[month] = json.load(f)
    
    return all_data

def analyze_trends():
    """Generate comprehensive historical analysis"""
    all_data = load_all_data()
    
    if len(all_data) < 2:
        print("Need at least 2 months of data for trend analysis")
        return
    
    analysis = {
        "analysis_date": datetime.now().isoformat(),
        "months_analyzed": sorted(all_data.keys()),
        "current_residence": all_data[max(all_data.keys())]["current_residence"],
        "monthly_stats": {},
        "trends": {},
        "property_tracking": {}
    }
    
    # Monthly statistics
    for month, data in all_data.items():
        stats = data.get("market_stats", {})
        listings = data.get("listings", [])
        
        analysis["monthly_stats"][month] = {
            "total_listings": len(listings),
            "avg_rent": stats.get("avg_rent", 0),
            "median_rent": stats.get("median_rent", 0),
            "avg_rent_per_sqft": stats.get("avg_rent_per_sqft", 0),
            "rent_range": {
                "min": min([l["rent"] for l in listings]) if listings else 0,
                "max": max([l["rent"] for l in listings]) if listings else 0
            }
        }
    
    # Calculate trends
    months = sorted(all_data.keys())
    
    if len(months) >= 2:
        latest = analysis["monthly_stats"][months[-1]]
        previous = analysis["monthly_stats"][months[-2]]
        
        analysis["trends"] = {
            "rent_change": latest["avg_rent"] - previous["avg_rent"],
            "rent_change_pct": ((latest["avg_rent"] - previous["avg_rent"]) / previous["avg_rent"] * 100) if previous["avg_rent"] > 0 else 0,
            "psqft_change": latest["avg_rent_per_sqft"] - previous["avg_rent_per_sqft"],
            "listing_count_change": latest["total_listings"] - previous["total_listings"],
            "market_direction": "up" if latest["avg_rent"] > previous["avg_rent"] else "down" if latest["avg_rent"] < previous["avg_rent"] else "stable"
        }
    
    # Track individual properties across months
    all_addresses = set()
    for data in all_data.values():
        for listing in data.get("listings", []):
            all_addresses.add(listing["address"])
    
    for address in all_addresses:
        history = []
        for month in months:
            for listing in all_data[month].get("listings", []):
                if listing["address"] == address:
                    history.append({
                        "month": month,
                        "rent": listing["rent"],
                        "sqft": listing["sqft"],
                        "rent_per_sqft": listing["rent_per_sqft"]
                    })
        
        if len(history) > 1:
            analysis["property_tracking"][address] = {
                "first_seen": history[0]["month"],
                "last_seen": history[-1]["month"],
                "months_listed": len(history),
                "price_changes": [
                    {
                        "month": history[i]["month"],
                        "rent_change": history[i]["rent"] - history[i-1]["rent"],
                        "new_rent": history[i]["rent"]
                    }
                    for i in range(1, len(history))
                    if history[i]["rent"] != history[i-1]["rent"]
                ]
            }
    
    return analysis

def generate_historical_report():
    """Generate a comprehensive historical report"""
    analysis = analyze_trends()
    if not analysis:
        return
    
    report = []
    report.append("# Nashville 37209 Historical Rent Analysis")
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append(f"Data period: {analysis['months_analyzed'][0]} to {analysis['months_analyzed'][-1]}")
    report.append("")
    
    # Current situation
    current = analysis["current_residence"]
    report.append("## Your Current Situation")
    report.append(f"- **Address**: {current['address']}")
    report.append(f"- **Rent**: ${current['rent']:,}/month (${current['rent']/current['sqft']:.2f}/sqft)")
    report.append(f"- **Size**: {current['bedrooms']}, {current['sqft']:,} sq ft")
    report.append("")
    
    # Monthly trends
    report.append("## Market Trends Over Time")
    report.append("| Month | Listings | Avg Rent | Median | $/sqft | Min-Max |")
    report.append("|-------|----------|----------|---------|---------|---------|")
    
    for month in analysis["months_analyzed"]:
        stats = analysis["monthly_stats"][month]
        report.append(f"| {month} | {stats['total_listings']} | ${stats['avg_rent']:,} | ${stats['median_rent']:,} | ${stats['avg_rent_per_sqft']:.2f} | ${stats['rent_range']['min']:,}-${stats['rent_range']['max']:,} |")
    
    report.append("")
    
    # Recent trends
    if "trends" in analysis:
        trends = analysis["trends"]
        report.append("## Recent Trends (Month-over-Month)")
        report.append(f"- **Market direction**: {trends['market_direction'].upper()}")
        report.append(f"- **Avg rent change**: ${trends['rent_change']:+,} ({trends['rent_change_pct']:+.1f}%)")
        report.append(f"- **Price/sqft change**: ${trends['psqft_change']:+.2f}")
        report.append(f"- **Listing count change**: {trends['listing_count_change']:+}")
        report.append("")
    
    # Property tracking
    if analysis["property_tracking"]:
        report.append("## Property History Tracking")
        long_term = {addr: data for addr, data in analysis["property_tracking"].items() if data["months_listed"] >= 2}
        
        if long_term:
            report.append("### Properties Listed Multiple Months")
            for address, data in long_term.items():
                report.append(f"**{address}**")
                report.append(f"- Listed: {data['first_seen']} to {data['last_seen']} ({data['months_listed']} months)")
                
                if data["price_changes"]:
                    report.append("- Price changes:")
                    for change in data["price_changes"]:
                        direction = "📈" if change["rent_change"] > 0 else "📉"
                        report.append(f"  - {change['month']}: ${change['rent_change']:+,} to ${change['new_rent']:,} {direction}")
                else:
                    report.append("- No price changes")
                report.append("")
    
    # Market insights
    report.append("## Market Insights")
    months_data = analysis["monthly_stats"]
    
    # Calculate volatility
    avg_rents = [data["avg_rent"] for data in months_data.values() if data["avg_rent"] > 0]
    if len(avg_rents) > 1:
        volatility = statistics.stdev(avg_rents)
        report.append(f"- **Market volatility**: ${volatility:.0f} (standard deviation of avg rent)")
    
    # Best/worst months
    if len(months_data) >= 3:
        best_month = min(months_data.keys(), key=lambda m: months_data[m]["avg_rent"])
        worst_month = max(months_data.keys(), key=lambda m: months_data[m]["avg_rent"])
        report.append(f"- **Best month for renters**: {best_month} (${months_data[best_month]['avg_rent']:,} avg)")
        report.append(f"- **Most expensive month**: {worst_month} (${months_data[worst_month]['avg_rent']:,} avg)")
    
    report.append("")
    
    # vs Your current rent
    latest_month = max(analysis["months_analyzed"])
    latest_avg = analysis["monthly_stats"][latest_month]["avg_rent"]
    current_rent = current["rent"]
    
    if latest_avg > current_rent:
        savings = latest_avg - current_rent
        report.append(f"💰 **You're saving ${savings:,}/month** vs current market average")
    else:
        overpay = current_rent - latest_avg
        report.append(f"💸 **You're paying ${overpay:,}/month above** current market average")
    
    # Save report
    reports_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/reports")
    report_file = reports_dir / f"historical-analysis-{datetime.now().strftime('%Y-%m-%d')}.md"
    
    report_text = "\n".join(report)
    with open(report_file, 'w') as f:
        f.write(report_text)
    
    print(f"📈 Historical analysis saved: {report_file}")
    return report_text

if __name__ == "__main__":
    report = generate_historical_report()
    if report:
        print("\n" + "="*80)
        print(report)