#!/usr/bin/env python3
"""
Helper script to find BP URLs by searching AWS documentation
"""

import json
import time

def search_bp_url(bp_id):
    """Search for a specific BP URL"""
    print(f"To find URL for {bp_id}:")
    print(f"1. Search: '{bp_id}' site:docs.aws.amazon.com")
    print(f"2. Look for latest version URLs")
    print(f"3. Add to bp_url_mapping.json")
    print()

def generate_search_queries():
    """Generate search queries for all BPs"""
    
    # All BP IDs that need URLs
    bp_ranges = {
        'OPS': [(1, 6), (2, 6), (3, 7), (4, 5), (5, 10), (6, 4), (7, 6), (8, 5), (9, 3), (10, 7), (11, 9)],
        'SEC': [(1, 8), (2, 6), (3, 9), (4, 4), (5, 4), (6, 5), (7, 4), (8, 4), (9, 3), (10, 8), (11, 8)],
        'REL': [(1, 6), (2, 5), (3, 3), (4, 4), (5, 7), (6, 7), (7, 4), (8, 5), (9, 4), (10, 3), (11, 7), (12, 5), (13, 5)],
        'PERF': [(1, 7), (2, 6), (3, 5), (4, 7), (5, 7)],
        'COST': [(1, 9), (2, 6), (3, 6), (4, 5), (5, 6), (6, 4), (7, 5), (8, 3), (9, 3), (10, 2), (11, 1)],
        'SUS': [(1, 1), (2, 6), (3, 5), (4, 8), (5, 4), (6, 5)]
    }
    
    print("Search queries to find BP URLs:")
    print("=" * 50)
    
    for prefix, sections in bp_ranges.items():
        print(f"\n{prefix} Pillar:")
        for section_num, bp_count in sections:
            for bp_num in range(1, bp_count + 1):
                bp_id = f"{prefix}{section_num:02d}-BP{bp_num:02d}"
                print(f'  "{bp_id}" site:docs.aws.amazon.com')

def main():
    """Main function"""
    print("BP URL Mapping Helper")
    print("=" * 30)
    print()
    print("Current verified mappings:")
    
    try:
        with open('scripts/bp_url_mapping.json', 'r') as f:
            mapping = json.load(f)
            for bp_id, url in sorted(mapping.items()):
                print(f"  {bp_id}: {url}")
    except FileNotFoundError:
        print("  No mapping file found")
    
    print()
    generate_search_queries()
    
    print()
    print("Instructions:")
    print("1. Use the search queries above to find BP URLs")
    print("2. Add verified URLs to scripts/bp_url_mapping.json")
    print("3. Run: python3 scripts/update_urls_from_mapping.py")

if __name__ == "__main__":
    main()
