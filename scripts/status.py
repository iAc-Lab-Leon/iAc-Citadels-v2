#!/usr/bin/env python3
import json
from pathlib import Path

data_dir = Path(__file__).parent.parent / 'data'
citadels = ['Citadel0_Master', 'Citadel1_Offline', 'Citadel2_Live']

print("\n" + "="*60)
print("iAc Citadels v2.0 - System Status")
print("="*60)

for citadel in citadels:
    metadata_file = data_dir / citadel / 'metadata.json'
    if metadata_file.exists():
        with open(metadata_file) as f:
            meta = json.load(f)
        print(f"\n{citadel}:")
        print(f"  Status: {meta.get('status', 'unknown')}")
        print(f"  Port: {meta.get('port', 'N/A')}")
        print(f"  Role: {meta.get('role', 'N/A')}")

print("\n" + "="*60 + "\n")
