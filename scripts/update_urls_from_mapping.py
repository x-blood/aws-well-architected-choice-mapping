#!/usr/bin/env python3
"""
Update BP URLs using exact mapping file
"""

import os
import re
import glob
import json

def load_url_mapping():
    """Load BP URL mapping from JSON file"""
    try:
        with open('scripts/bp_url_mapping.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Warning: bp_url_mapping.json not found")
        return {}

def get_fallback_urls():
    """Fallback URLs for sections/pillars"""
    return {
        'OPS': 'https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/',
        'SEC': 'https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/',
        'REL': 'https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/',
        'PERF': 'https://docs.aws.amazon.com/wellarchitected/latest/performance-efficiency-pillar/',
        'COST': 'https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/',
        'SUS': 'https://docs.aws.amazon.com/wellarchitected/latest/sustainability-pillar/'
    }

def update_checklist_url(file_path, bp_id, url_mapping, fallback_urls):
    """Update a single checklist file with mapped URL"""
    
    # Read current content
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Only update if BP has a non-empty URL in mapping
    if bp_id not in url_mapping or not url_mapping[bp_id]:
        # Remove existing reference section if BP has no URL
        if '## 参考資料' in content:
            # Remove reference section and preceding empty lines
            pattern = r'\n*## 参考資料\n\n- \[AWS Well-Architected Framework[^\]]*\]\([^\)]+\)\n*$'
            new_content = re.sub(pattern, '', content)
            
            # Write updated content
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
        return False
    
    url = url_mapping[bp_id]
    url_text = f"AWS Well-Architected Framework - {bp_id}"
    
    # Check if reference section exists
    if '## 参考資料' in content:
        # Replace existing reference section
        pattern = r'## 参考資料\n\n- \[AWS Well-Architected Framework[^\]]*\]\([^\)]+\)'
        replacement = f'## 参考資料\n\n- [{url_text}]({url})'
        new_content = re.sub(pattern, replacement, content)
    else:
        # Add new reference section with extra line break
        reference_section = f'\n\n## 参考資料\n\n- [{url_text}]({url})'
        
        # Insert before the last line if it's empty, or append
        lines = content.split('\n')
        if lines and lines[-1] == '':
            lines.insert(-1, reference_section.strip())
            new_content = '\n'.join(lines)
        else:
            new_content = content + reference_section
    
    # Write updated content
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    return True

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

def main():
    """Update all checklist files with mapped URLs"""
    
    url_mapping = load_url_mapping()
    fallback_urls = get_fallback_urls()
    
    base_path = 'lenses/aws_well-architected_framework'
    pattern = f"{base_path}/**/*_checklist.md"
    files = glob.glob(pattern, recursive=True)
    
    updated_count = 0
    removed_count = 0
    
    for file_path in files:
        # Extract BP ID from filename
        filename = os.path.basename(file_path)
        bp_match = re.match(r'([A-Z]+\d{2}-BP\d{2})_checklist\.md', filename)
        
        if bp_match:
            bp_id = bp_match.group(1)
            if update_checklist_url(file_path, bp_id, url_mapping, fallback_urls):
                updated_count += 1
            else:
                # Check if we removed a reference section
                with open(file_path, 'r', encoding='utf-8') as f:
                    if '## 参考資料' not in f.read():
                        removed_count += 1
    
    filled_urls = len([url for url in url_mapping.values() if url])
    empty_urls = len([url for url in url_mapping.values() if not url])
    
    print(f"Updated {updated_count} checklist files with specific URLs")
    print(f"Removed reference sections from {removed_count} files (no URL available)")
    print(f"Mapping status: {filled_urls} filled URLs, {empty_urls} empty URLs")

if __name__ == "__main__":
    main()
