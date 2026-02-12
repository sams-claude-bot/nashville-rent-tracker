#!/usr/bin/env python3
"""
Create monthly snapshot for historical analysis
This preserves each month's data permanently for trend analysis
"""

import json
import os
from datetime import datetime
from pathlib import Path
import shutil

def create_monthly_snapshot(month=None):
    """Create a permanent snapshot of the current month's data"""
    if not month:
        month = datetime.now().strftime("%Y-%m")
    
    data_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/data")
    archive_dir = data_dir / "historical"
    archive_dir.mkdir(exist_ok=True)
    
    current_file = data_dir / f"baseline-{month}.json"
    archive_file = archive_dir / f"snapshot-{month}.json"
    
    if not current_file.exists():
        print(f"No current data file found: {current_file}")
        return
    
    # Load current data and add snapshot metadata
    with open(current_file) as f:
        data = json.load(f)
    
    # Add snapshot metadata
    data["snapshot_meta"] = {
        "snapshot_date": datetime.now().isoformat(),
        "month": month,
        "type": "monthly_snapshot",
        "listings_count": len(data.get("listings", [])),
        "data_sources": data.get("data_sources", []),
        "collection_method": data.get("collection_method", "manual")
    }
    
    # Save permanent snapshot
    with open(archive_file, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"📸 Monthly snapshot created: {archive_file}")
    print(f"   Listings: {len(data.get('listings', []))}")
    print(f"   Avg rent: ${data.get('market_stats', {}).get('avg_rent', 0):,}")
    
    # Update the index of snapshots
    update_snapshot_index()
    
    return archive_file

def update_snapshot_index():
    """Maintain an index of all historical snapshots"""
    data_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/data")
    archive_dir = data_dir / "historical"
    index_file = archive_dir / "index.json"
    
    snapshots = []
    for snapshot_file in sorted(archive_dir.glob("snapshot-*.json")):
        month = snapshot_file.stem.replace("snapshot-", "")
        
        try:
            with open(snapshot_file) as f:
                data = json.load(f)
            
            snapshots.append({
                "month": month,
                "file": str(snapshot_file),
                "listings_count": len(data.get("listings", [])),
                "avg_rent": data.get("market_stats", {}).get("avg_rent", 0),
                "snapshot_date": data.get("snapshot_meta", {}).get("snapshot_date", "unknown"),
                "collection_method": data.get("collection_method", "manual")
            })
        except Exception as e:
            print(f"Error reading {snapshot_file}: {e}")
    
    index_data = {
        "created": datetime.now().isoformat(),
        "total_snapshots": len(snapshots),
        "date_range": {
            "first": snapshots[0]["month"] if snapshots else None,
            "last": snapshots[-1]["month"] if snapshots else None
        },
        "snapshots": snapshots
    }
    
    with open(index_file, 'w') as f:
        json.dump(index_data, f, indent=2)
    
    print(f"📋 Updated snapshot index: {len(snapshots)} total snapshots")

def list_snapshots():
    """List all available historical snapshots"""
    archive_dir = Path("/home/sam/.openclaw/workspace/rent-tracker/data/historical")
    index_file = archive_dir / "index.json"
    
    if not index_file.exists():
        print("No historical snapshots found")
        return
    
    with open(index_file) as f:
        index = json.load(f)
    
    print(f"📊 Historical Snapshots ({index['total_snapshots']} total)")
    print(f"Date range: {index['date_range']['first']} to {index['date_range']['last']}")
    print()
    
    for snapshot in index["snapshots"]:
        print(f"{snapshot['month']}: {snapshot['listings_count']} listings, avg ${snapshot['avg_rent']:,}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "list":
            list_snapshots()
        else:
            # Create snapshot for specific month
            create_monthly_snapshot(sys.argv[1])
    else:
        # Create snapshot for current month
        create_monthly_snapshot()