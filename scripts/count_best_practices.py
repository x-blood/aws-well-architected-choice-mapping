#!/usr/bin/env python3
"""
AWS Well-Architected Framework Best Practice Counter
Count the number of best practices in each section across all pillars
"""

import pdfplumber
import re
import sys

def count_best_practices_in_pdf(pdf_path, pillar_prefix):
    """Count best practices by section in a PDF"""
    sections = {}
    
    with pdfplumber.open(pdf_path) as pdf:
        # Look for table of contents or section listings
        for page_num in range(min(10, len(pdf.pages))):  # Check first 10 pages for TOC
            page = pdf.pages[page_num]
            page_text = page.extract_text()
            
            if page_text:
                lines = page_text.split('\n')
                for line in lines:
                    # Match pattern like SEC01-BP01, OPS02-BP03, etc.
                    pattern = f'{pillar_prefix}(\\d+)-BP(\\d+)'
                    match = re.search(pattern, line)
                    if match:
                        section = f"{pillar_prefix}{match.group(1)}"
                        bp_num = int(match.group(2))
                        
                        if section not in sections:
                            sections[section] = 0
                        sections[section] = max(sections[section], bp_num)
    
    return sections

def main():
    """Main function"""
    pillar_configs = {
        'OPS': {'pdf': 'docs/doc_ops.pdf', 'name': 'Operational Excellence'},
        'SEC': {'pdf': 'docs/doc_sec.pdf', 'name': 'Security'},
        'REL': {'pdf': 'docs/doc_rel.pdf', 'name': 'Reliability'},
        'PERF': {'pdf': 'docs/doc_perf.pdf', 'name': 'Performance Efficiency'},
        'COST': {'pdf': 'docs/doc_cost.pdf', 'name': 'Cost Optimization'},
        'SUS': {'pdf': 'docs/doc_sus.pdf', 'name': 'Sustainability'}
    }
    
    if len(sys.argv) > 1:
        # Count for specific pillar
        pillar = sys.argv[1].upper()
        if pillar in pillar_configs:
            config = pillar_configs[pillar]
            sections = count_best_practices_in_pdf(config['pdf'], pillar)
            
            print(f"=== {config['name']} Pillar ({pillar}) ===")
            for section in sorted(sections.keys()):
                print(f"{section}: {sections[section]} best practices")
            
            total = sum(sections.values())
            print(f"\\nTotal: {total} best practices across {len(sections)} sections")
        else:
            print(f"Unknown pillar: {pillar}")
            print("Available pillars: OPS, SEC, REL, PERF, COST, SUS")
    else:
        # Count for all pillars
        print("AWS Well-Architected Framework Best Practices Count\\n")
        
        grand_total = 0
        for pillar, config in pillar_configs.items():
            try:
                sections = count_best_practices_in_pdf(config['pdf'], pillar)
                
                print(f"=== {config['name']} Pillar ({pillar}) ===")
                for section in sorted(sections.keys()):
                    print(f"  {section}: {sections[section]} BPs")
                
                total = sum(sections.values())
                grand_total += total
                print(f"  Subtotal: {total} BPs across {len(sections)} sections\\n")
                
            except FileNotFoundError:
                print(f"  PDF not found: {config['pdf']}\\n")
        
        print(f"Grand Total: {grand_total} best practices")

if __name__ == "__main__":
    main()
