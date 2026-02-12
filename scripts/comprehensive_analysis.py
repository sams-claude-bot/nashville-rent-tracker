#!/usr/bin/env python3
"""
Comprehensive quarterly Nashville rental market analysis
Goes beyond monthly reports to provide deep market intelligence
"""

import json
from datetime import datetime, timedelta
from pathlib import Path
import statistics
from collections import defaultdict

def load_all_rental_data():
    """Load all historical rental data for comprehensive analysis"""
    data_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/data")
    historical_dir = data_dir / "historical"
    
    all_snapshots = {}
    all_listings = []
    
    # Load all monthly snapshots
    for snapshot_file in sorted(historical_dir.glob("snapshot-*.json")):
        month = snapshot_file.stem.replace("snapshot-", "")
        try:
            with open(snapshot_file) as f:
                data = json.load(f)
                all_snapshots[month] = data
                
                # Collect all listings with month info
                for listing in data.get("listings", []):
                    listing_copy = listing.copy()
                    listing_copy["collection_month"] = month
                    all_listings.append(listing_copy)
        except Exception as e:
            print(f"Error loading {snapshot_file}: {e}")
    
    return all_snapshots, all_listings

def analyze_property_lifecycle(all_listings):
    """Track individual properties across multiple months"""
    property_history = defaultdict(list)
    
    # Group by address
    for listing in all_listings:
        address = listing.get("address", "unknown")
        property_history[address].append({
            "month": listing.get("collection_month"),
            "rent": listing.get("rent"),
            "rent_per_sqft": listing.get("rent_per_sqft"),
            "listing_date": listing.get("listing_date"),
            "added_to_tracker": listing.get("added_to_tracker"),
            "notes": listing.get("notes", "")
        })
    
    lifecycle_analysis = {
        "long_term_listings": [],
        "price_changes": [],
        "quick_turnovers": [],
        "market_patterns": {}
    }
    
    for address, history in property_history.items():
        if len(history) > 1:
            history.sort(key=lambda x: x["month"])
            
            # Long-term listings (3+ months)
            if len(history) >= 3:
                lifecycle_analysis["long_term_listings"].append({
                    "address": address,
                    "months_listed": len(history),
                    "first_seen": history[0]["month"],
                    "last_seen": history[-1]["month"],
                    "rent_stability": all(h["rent"] == history[0]["rent"] for h in history),
                    "current_rent": history[-1]["rent"]
                })
            
            # Price changes
            for i in range(1, len(history)):
                if history[i]["rent"] != history[i-1]["rent"]:
                    change = history[i]["rent"] - history[i-1]["rent"]
                    lifecycle_analysis["price_changes"].append({
                        "address": address,
                        "from_month": history[i-1]["month"],
                        "to_month": history[i]["month"],
                        "rent_change": change,
                        "percent_change": (change / history[i-1]["rent"]) * 100,
                        "new_rent": history[i]["rent"]
                    })
    
    return lifecycle_analysis

def analyze_market_patterns(all_snapshots):
    """Identify seasonal and trend patterns"""
    months = sorted(all_snapshots.keys())
    
    if len(months) < 2:
        return {"error": "Need at least 2 months of data"}
    
    monthly_stats = []
    for month in months:
        data = all_snapshots[month]
        stats = data.get("market_stats", {})
        listings = data.get("listings", [])
        
        monthly_stats.append({
            "month": month,
            "listing_count": len(listings),
            "avg_rent": stats.get("avg_rent", 0),
            "median_rent": stats.get("median_rent", 0),
            "avg_rent_per_sqft": stats.get("avg_rent_per_sqft", 0)
        })
    
    # Calculate trends
    avg_rents = [m["avg_rent"] for m in monthly_stats if m["avg_rent"] > 0]
    rent_per_sqft = [m["avg_rent_per_sqft"] for m in monthly_stats if m["avg_rent_per_sqft"] > 0]
    listing_counts = [m["listing_count"] for m in monthly_stats]
    
    patterns = {
        "monthly_progression": monthly_stats,
        "rent_trend": "stable",
        "market_tightness": "unknown",
        "seasonal_insights": []
    }
    
    if len(avg_rents) >= 3:
        # Calculate rent trend
        if avg_rents[-1] > avg_rents[0] * 1.05:
            patterns["rent_trend"] = "increasing"
        elif avg_rents[-1] < avg_rents[0] * 0.95:
            patterns["rent_trend"] = "decreasing"
        else:
            patterns["rent_trend"] = "stable"
        
        # Market tightness (fewer listings = tighter market)
        if len(listing_counts) >= 2:
            recent_avg = sum(listing_counts[-2:]) / 2
            early_avg = sum(listing_counts[:2]) / 2
            
            if recent_avg < early_avg * 0.8:
                patterns["market_tightness"] = "tightening"
            elif recent_avg > early_avg * 1.2:
                patterns["market_tightness"] = "loosening"
            else:
                patterns["market_tightness"] = "stable"
    
    return patterns

def generate_comprehensive_report():
    """Generate the big quarterly analysis report"""
    print("🏠 Generating Comprehensive Nashville 37209 Rental Analysis...")
    
    all_snapshots, all_listings = load_all_rental_data()
    
    if len(all_snapshots) < 2:
        print("❌ Need at least 2 months of data for comprehensive analysis")
        return
    
    print(f"📊 Analyzing {len(all_snapshots)} months of data ({len(all_listings)} total listings)")
    
    # Load current residence info
    latest_month = max(all_snapshots.keys())
    current_residence = all_snapshots[latest_month].get("current_residence", {})
    
    # Run analyses
    lifecycle_analysis = analyze_property_lifecycle(all_listings)
    market_patterns = analyze_market_patterns(all_snapshots)
    
    # Generate report
    report = []
    report.append("# 📊 COMPREHENSIVE NASHVILLE 37209 RENTAL MARKET ANALYSIS")
    report.append(f"**Report Date:** {datetime.now().strftime('%B %d, %Y')}")
    report.append(f"**Analysis Period:** {min(all_snapshots.keys())} to {max(all_snapshots.keys())}")
    report.append(f"**Total Data Points:** {len(all_listings)} listings across {len(all_snapshots)} months")
    report.append("")
    
    # Current situation
    report.append("## 🏠 Your Current Situation")
    report.append(f"- **Address:** {current_residence.get('address', 'N/A')}")
    report.append(f"- **Rent:** ${current_residence.get('rent', 0):,}/month")
    report.append(f"- **Size:** {current_residence.get('bedrooms', 'N/A')}, {current_residence.get('sqft', 0):,} sq ft")
    if current_residence.get('rent') and current_residence.get('sqft'):
        your_psqft = current_residence['rent'] / current_residence['sqft']
        report.append(f"- **Your rate:** ${your_psqft:.2f}/sqft")
    report.append("")
    
    # Market evolution
    report.append("## 📈 Market Evolution Over Time")
    if market_patterns.get("monthly_progression"):
        report.append("| Month | Listings | Avg Rent | Median | $/sqft |")
        report.append("|-------|----------|----------|---------|--------|")
        
        for month_data in market_patterns["monthly_progression"]:
            report.append(f"| {month_data['month']} | {month_data['listing_count']} | ${month_data['avg_rent']:,} | ${month_data['median_rent']:,} | ${month_data['avg_rent_per_sqft']:.2f} |")
        report.append("")
    
    # Market trends
    report.append("## 🎯 Market Trend Analysis")
    report.append(f"- **Rent Trend:** {market_patterns.get('rent_trend', 'unknown').title()}")
    report.append(f"- **Market Tightness:** {market_patterns.get('market_tightness', 'unknown').title()}")
    
    if market_patterns["rent_trend"] == "increasing":
        report.append("  - 💰 Rents are rising - earlier moves may save money")
    elif market_patterns["rent_trend"] == "decreasing":
        report.append("  - 📉 Rents are dropping - waiting might yield better deals")
    else:
        report.append("  - ⚖️ Market is stable - good time for methodical searching")
    
    if market_patterns["market_tightness"] == "tightening":
        report.append("  - ⚡ Fewer listings available - act fast on good properties")
    elif market_patterns["market_tightness"] == "loosening":
        report.append("  - 🔍 More options appearing - buyers market conditions")
    report.append("")
    
    # Property lifecycle insights
    report.append("## 🏡 Property Lifecycle Analysis")
    
    long_term = lifecycle_analysis.get("long_term_listings", [])
    if long_term:
        report.append(f"### Properties Listed 3+ Months ({len(long_term)} total)")
        report.append("*These properties may be overpriced or have issues*")
        report.append("")
        
        for prop in sorted(long_term, key=lambda x: x["months_listed"], reverse=True)[:5]:
            stability = "stable pricing" if prop["rent_stability"] else "price changes"
            report.append(f"- **{prop['address']}**: {prop['months_listed']} months, ${prop['current_rent']:,} ({stability})")
        report.append("")
    
    price_changes = lifecycle_analysis.get("price_changes", [])
    if price_changes:
        increases = [p for p in price_changes if p["rent_change"] > 0]
        decreases = [p for p in price_changes if p["rent_change"] < 0]
        
        report.append(f"### Price Changes Observed")
        report.append(f"- **Rent increases:** {len(increases)} properties")
        report.append(f"- **Rent decreases:** {len(decreases)} properties")
        
        if decreases:
            report.append(f"- **Biggest price drop:** ${abs(min(decreases, key=lambda x: x['rent_change'])['rent_change']):,}")
        if increases:
            report.append(f"- **Biggest price increase:** ${max(increases, key=lambda x: x['rent_change'])['rent_change']:,}")
        report.append("")
    
    # Market opportunities
    report.append("## 💎 Current Market Opportunities")
    
    # Find best value properties from latest data
    latest_data = all_snapshots[latest_month]
    current_listings = latest_data.get("listings", [])
    
    if current_listings and current_residence.get('rent'):
        your_rent = current_residence['rent']
        your_psqft = current_residence['rent'] / current_residence['sqft'] if current_residence.get('sqft') else 999
        
        # Better deals than your current place
        better_deals = [l for l in current_listings 
                       if l.get('rent_per_sqft', 999) < your_psqft 
                       and l.get('rent', 999999) <= your_rent]
        
        if better_deals:
            report.append(f"### Better Deals Than Your Current Place")
            for deal in sorted(better_deals, key=lambda x: x.get('rent_per_sqft', 999))[:3]:
                savings = your_rent - deal['rent']
                report.append(f"- **{deal['address']}**: ${deal['rent']:,} (save ${savings:,}/month, ${deal.get('rent_per_sqft', 0):.2f}/sqft)")
            report.append("")
    
    # Strategic recommendations
    report.append("## 🎯 Strategic Recommendations")
    
    if market_patterns["rent_trend"] == "increasing" and market_patterns["market_tightness"] == "tightening":
        report.append("🚨 **High Priority:** Rents rising + fewer options = move quickly on good deals")
    elif market_patterns["rent_trend"] == "decreasing" and market_patterns["market_tightness"] == "loosening":
        report.append("⏱️ **Patient Strategy:** Rents falling + more options = wait for better deals")
    elif market_patterns["market_tightness"] == "tightening":
        report.append("⚡ **Act Fast Strategy:** Fewer options available - grab good deals immediately")
    elif market_patterns["rent_trend"] == "increasing":
        report.append("💰 **Cost Control Strategy:** Rents rising - move soon to lock current rates")
    else:
        report.append("⚖️ **Balanced Strategy:** Stable market - take time to find the right fit")
    
    if long_term:
        report.append("🔍 **Negotiation Opportunity:** Properties listed 3+ months may accept lower offers")
    
    if price_changes and any(p["rent_change"] < 0 for p in price_changes):
        report.append("📉 **Price Drop Alerts:** Some properties have reduced rents - investigate why")
    
    report.append("")
    report.append("---")
    report.append("*This comprehensive analysis covers all collected Nashville 37209 rental data.*")
    report.append("*Use this intelligence to make informed housing decisions! 🏠*")
    
    # Save report
    reports_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/reports")
    report_file = reports_dir / f"comprehensive-analysis-{datetime.now().strftime('%Y-%m-%d')}.md"
    
    report_text = "\n".join(report)
    with open(report_file, 'w') as f:
        f.write(report_text)
    
    print(f"📈 Comprehensive analysis complete: {report_file}")
    return report_text

if __name__ == "__main__":
    report = generate_comprehensive_report()
    if report:
        print("\n" + "="*80)
        print(report[:2500])  # Show first part
        if len(report) > 2500:
            print(f"\n... ({len(report)} total characters - full report saved to file)")