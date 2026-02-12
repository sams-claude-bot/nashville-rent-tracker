#!/usr/bin/env python3
"""
Weekly property check - lighter weight than monthly analysis
Focuses on identifying new listings and quick market pulse
"""

import json
from datetime import datetime, timedelta
from pathlib import Path

def weekly_check():
    """Quick weekly check for new properties and market pulse"""
    data_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/data")
    current_month = datetime.now().strftime("%Y-%m")
    data_file = data_dir / f"baseline-{current_month}.json"
    
    if not data_file.exists():
        print(f"No data file found: {data_file}")
        print("Run add_listing.py to add your first property this month")
        return
    
    with open(data_file) as f:
        data = json.load(f)
    
    listings = data.get("listings", [])
    current_residence = data["current_residence"]
    
    print(f"🏠 Weekly Market Check - Nashville 37209")
    print(f"📅 {datetime.now().strftime('%A, %B %d, %Y')}")
    print("="*50)
    
    if not listings:
        print("No listings tracked yet this month.")
        print("Browse Zillow/Realtor and add properties with add_listing.py")
        return
    
    # Current market snapshot
    rents = [l["rent"] for l in listings]
    avg_rent = sum(rents) / len(rents)
    median_rent = sorted(rents)[len(rents) // 2]
    
    print(f"📊 Current Market Snapshot:")
    print(f"   Properties tracked: {len(listings)}")
    print(f"   Average rent: ${avg_rent:,.0f}")
    print(f"   Median rent: ${median_rent:,}")
    print(f"   Your current rent: ${current_residence['rent']:,}")
    
    # Market comparison
    if avg_rent > current_residence['rent']:
        diff = avg_rent - current_residence['rent']
        print(f"   💰 Market is ${diff:,.0f} MORE than your rent")
    else:
        diff = current_residence['rent'] - avg_rent
        print(f"   💸 Market is ${diff:,.0f} LESS than your rent")
    
    print()
    
    # Recent additions (this week)
    week_ago = datetime.now() - timedelta(days=7)
    recent_listings = []
    
    for listing in listings:
        try:
            added_date = datetime.fromisoformat(listing.get("added_to_tracker", ""))
            if added_date >= week_ago:
                recent_listings.append(listing)
        except (ValueError, TypeError):
            pass
    
    if recent_listings:
        print(f"🆕 Added This Week ({len(recent_listings)}):")
        for listing in recent_listings:
            rent_per_sqft = f"${listing.get('rent_per_sqft', 0):.2f}/sqft"
            print(f"   • {listing['address']}: ${listing['rent']:,} ({listing['bedrooms']}, {listing['sqft']:,}sqft, {rent_per_sqft})")
        print()
    
    # Best deals vs your current place
    your_rent_per_sqft = current_residence['rent'] / current_residence['sqft']
    good_deals = [l for l in listings if l.get('rent_per_sqft', 999) < your_rent_per_sqft and l['rent'] <= current_residence['rent']]
    
    if good_deals:
        print(f"💎 Better Deals Than Your Place (${your_rent_per_sqft:.2f}/sqft):")
        for deal in sorted(good_deals, key=lambda x: x.get('rent_per_sqft', 999)):
            savings = current_residence['rent'] - deal['rent']
            print(f"   • {deal['address']}: ${deal['rent']:,} (save ${savings:,}/month, ${deal.get('rent_per_sqft', 0):.2f}/sqft)")
        print()
    else:
        print(f"🎯 No better deals found yet (you're at ${your_rent_per_sqft:.2f}/sqft)")
        print()
    
    # Properties worth considering (better value than yours)
    worth_considering = [l for l in listings if l.get('rent_per_sqft', 999) <= your_rent_per_sqft * 1.1]  # Within 10% of your rate
    
    if worth_considering and len(worth_considering) != len(listings):
        print(f"🎯 Worth Considering (similar or better $/sqft):")
        for prop in sorted(worth_considering, key=lambda x: x.get('rent_per_sqft', 999)):
            print(f"   • {prop['address']}: ${prop['rent']:,} ({prop['bedrooms']}, {prop['sqft']:,}sqft, ${prop.get('rent_per_sqft', 0):.2f}/sqft)")
        print()
    
    # Quick recommendations
    print("📋 This Week's Action Items:")
    print("   □ Browse Zillow/Realtor for NEW house listings in 37209")
    print("   □ Look at any bedroom count, any price range")
    print("   □ Focus on houses with office/den spaces if available")  
    print("   □ Check if any previous good deals are still available")
    print("   □ Add promising properties with: python3 add_listing.py")
    
    if len(listings) >= 5:
        print("   □ Consider reaching out to promising landlords")
    
    print()
    print("🔗 Quick Links:")
    print("   • Zillow 37209: https://www.zillow.com/37209-nashville-tn/rentals/")
    print("   • Realtor 37209: https://www.realtor.com/rentals/Nashville_TN/zip-37209")

if __name__ == "__main__":
    weekly_check()