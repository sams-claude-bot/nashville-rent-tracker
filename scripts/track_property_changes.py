#!/usr/bin/env python3
"""
Track individual property changes over time
Identifies price changes, new listings, removed listings
"""

import json
from datetime import datetime
from pathlib import Path

def track_property_changes():
    """Compare current month with previous months to track property changes"""
    data_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/data")
    historical_dir = data_dir / "historical"
    
    # Load all snapshots
    snapshots = {}
    for snapshot_file in sorted(historical_dir.glob("snapshot-*.json")):
        month = snapshot_file.stem.replace("snapshot-", "")
        with open(snapshot_file) as f:
            snapshots[month] = json.load(f)
    
    if len(snapshots) < 2:
        print("Need at least 2 months of data for change tracking")
        return
    
    months = sorted(snapshots.keys())
    current_month = months[-1]
    previous_month = months[-2]
    
    current_listings = {l["address"]: l for l in snapshots[current_month].get("listings", [])}
    previous_listings = {l["address"]: l for l in snapshots[previous_month].get("listings", [])}
    
    changes = {
        "analysis_date": datetime.now().isoformat(),
        "comparison": f"{previous_month} vs {current_month}",
        "new_listings": [],
        "removed_listings": [],
        "price_changes": [],
        "unchanged_properties": []
    }
    
    # Find new listings
    for address, listing in current_listings.items():
        if address not in previous_listings:
            changes["new_listings"].append({
                "address": address,
                "rent": listing["rent"],
                "bedrooms": listing["bedrooms"],
                "sqft": listing["sqft"],
                "rent_per_sqft": listing["rent_per_sqft"]
            })
    
    # Find removed listings
    for address, listing in previous_listings.items():
        if address not in current_listings:
            changes["removed_listings"].append({
                "address": address,
                "last_rent": listing["rent"],
                "bedrooms": listing["bedrooms"],
                "sqft": listing["sqft"]
            })
    
    # Find price changes
    for address in current_listings:
        if address in previous_listings:
            current = current_listings[address]
            previous = previous_listings[address]
            
            if current["rent"] != previous["rent"]:
                change_amount = current["rent"] - previous["rent"]
                change_pct = (change_amount / previous["rent"]) * 100
                
                changes["price_changes"].append({
                    "address": address,
                    "previous_rent": previous["rent"],
                    "current_rent": current["rent"],
                    "change_amount": change_amount,
                    "change_pct": change_pct,
                    "bedrooms": current["bedrooms"],
                    "sqft": current["sqft"]
                })
            else:
                changes["unchanged_properties"].append({
                    "address": address,
                    "rent": current["rent"],
                    "months_stable": 2  # We'll enhance this later to track longer periods
                })
    
    # Save changes log
    changes_dir = data_dir / "changes"
    changes_dir.mkdir(exist_ok=True)
    
    changes_file = changes_dir / f"changes-{current_month}.json"
    with open(changes_file, 'w') as f:
        json.dump(changes, f, indent=2)
    
    print(f"📊 Property changes tracked: {changes_file}")
    print(f"   New listings: {len(changes['new_listings'])}")
    print(f"   Removed listings: {len(changes['removed_listings'])}")
    print(f"   Price changes: {len(changes['price_changes'])}")
    print(f"   Unchanged: {len(changes['unchanged_properties'])}")
    
    return changes

def generate_changes_report():
    """Generate a human-readable report of property changes"""
    changes = track_property_changes()
    if not changes:
        return
    
    report = []
    report.append(f"# Property Changes Report")
    report.append(f"**Comparison**: {changes['comparison']}")
    report.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append("")
    
    # New listings
    if changes["new_listings"]:
        report.append(f"## 🆕 New Listings ({len(changes['new_listings'])})")
        for listing in changes["new_listings"]:
            report.append(f"- **{listing['address']}**: ${listing['rent']:,} ({listing['bedrooms']}, {listing['sqft']:,}sqft, ${listing['rent_per_sqft']:.2f}/sqft)")
        report.append("")
    
    # Price changes
    if changes["price_changes"]:
        report.append(f"## 💰 Price Changes ({len(changes['price_changes'])})")
        for change in sorted(changes["price_changes"], key=lambda x: abs(x["change_amount"]), reverse=True):
            direction = "📈" if change["change_amount"] > 0 else "📉"
            report.append(f"- **{change['address']}**: ${change['previous_rent']:,} → ${change['current_rent']:,} ({change['change_amount']:+,}, {change['change_pct']:+.1f}%) {direction}")
        report.append("")
    
    # Removed listings
    if changes["removed_listings"]:
        report.append(f"## 🚫 No Longer Available ({len(changes['removed_listings'])})")
        for listing in changes["removed_listings"]:
            report.append(f"- **{listing['address']}**: Was ${listing['last_rent']:,} ({listing['bedrooms']}, {listing['sqft']:,}sqft)")
        report.append("")
    
    # Market insights
    report.append("## 📊 Market Insights")
    
    if changes["price_changes"]:
        price_increases = [c for c in changes["price_changes"] if c["change_amount"] > 0]
        price_decreases = [c for c in changes["price_changes"] if c["change_amount"] < 0]
        
        report.append(f"- **Price increases**: {len(price_increases)} properties")
        report.append(f"- **Price decreases**: {len(price_decreases)} properties")
        
        if price_increases:
            avg_increase = sum(c["change_amount"] for c in price_increases) / len(price_increases)
            report.append(f"- **Avg increase**: ${avg_increase:.0f}")
        
        if price_decreases:
            avg_decrease = sum(c["change_amount"] for c in price_decreases) / len(price_decreases)
            report.append(f"- **Avg decrease**: ${abs(avg_decrease):.0f}")
    
    inventory_change = len(changes["new_listings"]) - len(changes["removed_listings"])
    if inventory_change > 0:
        report.append(f"- **Market inventory**: +{inventory_change} properties (more options)")
    elif inventory_change < 0:
        report.append(f"- **Market inventory**: {inventory_change} properties (tighter market)")
    else:
        report.append("- **Market inventory**: No net change")
    
    # Save report
    reports_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/reports")
    report_file = reports_dir / f"changes-{changes['comparison'].replace(' vs ', '-to-')}.md"
    
    report_text = "\n".join(report)
    with open(report_file, 'w') as f:
        f.write(report_text)
    
    print(f"📝 Changes report saved: {report_file}")
    return report_text

if __name__ == "__main__":
    report = generate_changes_report()
    if report:
        print("\n" + "="*60)
        print(report)