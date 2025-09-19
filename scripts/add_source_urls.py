#!/usr/bin/env python3
"""
Add source document URLs to BP checklists
"""

import os
import re
import glob

def add_urls_to_checklists():
    """Add source URLs to all BP checklist files"""
    
    # AWS Well-Architected Framework pillar URLs
    pillar_urls = {
        'OPS': 'https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/',
        'SEC': 'https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/',
        'REL': 'https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/',
        'PERF': 'https://docs.aws.amazon.com/wellarchitected/latest/performance-efficiency-pillar/',
        'COST': 'https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/',
        'SUS': 'https://docs.aws.amazon.com/wellarchitected/latest/sustainability-pillar/'
    }
    
    base_path = 'lenses/aws_well-architected_framework'
    
    # Find all checklist files
    pattern = f"{base_path}/**/*_checklist.md"
    files = glob.glob(pattern, recursive=True)
    
    updated_count = 0
    
    for file_path in files:
        # Extract BP ID from filename
        filename = os.path.basename(file_path)
        bp_match = re.match(r'([A-Z]+\d{2})-BP\d{2}_checklist\.md', filename)
        
        if not bp_match:
            continue
            
        section_id = bp_match.group(1)
        prefix = re.match(r'([A-Z]+)', section_id).group(1)
        
        if prefix not in pillar_urls:
            continue
            
        # Read current content
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if URL already exists
        if '## 参考資料' in content or 'docs.aws.amazon.com' in content:
            continue
            
        # Add URL section
        url_section = f"\n\n## 参考資料\n\n- [AWS Well-Architected Framework - {get_pillar_name(prefix)}]({pillar_urls[prefix]})\n"
        
        # Insert before the last line (if it's empty) or append
        lines = content.split('\n')
        if lines and lines[-1] == '':
            lines.insert(-1, url_section.strip())
            new_content = '\n'.join(lines)
        else:
            new_content = content + url_section
        
        # Write updated content
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        updated_count += 1
    
    print(f"Updated {updated_count} checklist files with source URLs")

def get_pillar_name(prefix):
    """Get pillar name from prefix"""
    pillar_names = {
        'OPS': 'Operational Excellence Pillar',
        'SEC': 'Security Pillar',
        'REL': 'Reliability Pillar',
        'PERF': 'Performance Efficiency Pillar',
        'COST': 'Cost Optimization Pillar',
        'SUS': 'Sustainability Pillar'
    }
    return pillar_names.get(prefix, f'{prefix} Pillar')

if __name__ == "__main__":
    add_urls_to_checklists()
