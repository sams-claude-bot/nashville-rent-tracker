#!/usr/bin/env python3
"""
Manual listing entry script for Nashville 37209 rent tracker
Usage: python3 add_listing.py
"""

import json
import os
from datetime import datetime

def add_listing():
    data_dir = "/home/sam/.openclaw/workspace/rent-tracker/data"
    current_month = datetime.now().strftime("%Y-%m")
    data_file = f"{data_dir}/baseline-{current_month}.json"
    
    # Load existing data
    if os.path.exists(data_file):
        with open(data_file, 'r') as f:
            data = json.load(f)
    else:
        print(f"Data file {data_file} not found!")
        return
    
    print("\n=== Add New Rental Listing ===")
    
    listing = {
        "address": input("Address: "),
        "rent": int(input("Monthly rent ($): ")),
        "bedrooms": input("Bedrooms (e.g., '3', '3+den'): "),
        "bathrooms": float(input("Bathrooms: ")),
        "sqft": int(input("Square feet: ")),
        "property_type": input("Type (house/townhome/duplex/apartment): "),
        "listing_date": input("Date first seen (YYYY-MM-DD): "),
        "source": input("Source (zillow/realtor/etc): "),
        "url": input("Listing URL: "),
        "notes": input("Notes (optional): "),
        "added_to_tracker": datetime.now().isoformat()
    }
    
    # Calculate rent per sqft
    listing["rent_per_sqft"] = round(listing["rent"] / listing["sqft"], 2)
    
    data["listings"].append(listing)
    
    # Update stats
    rents = [l["rent"] for l in data["listings"]]
    sqfts = [l["sqft"] for l in data["listings"]]
    
    data["market_stats"] = {
        "total_found": len(data["listings"]),
        "avg_rent": round(sum(rents) / len(rents)),
        "median_rent": sorted(rents)[len(rents) // 2],
        "avg_rent_per_sqft": round(sum(l["rent_per_sqft"] for l in data["listings"]) / len(data["listings"]), 2),
        "last_updated": datetime.now().isoformat()
    }
    
    # Save updated data
    with open(data_file, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"\n✅ Added listing! Total listings: {len(data['listings'])}")
    print(f"📊 Current avg rent: ${data['market_stats']['avg_rent']:,}")
    print(f"📏 Avg rent/sqft: ${data['market_stats']['avg_rent_per_sqft']:.2f}")

if __name__ == "__main__":
    add_listing()