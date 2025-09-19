#!/usr/bin/env python3
"""
AWS Well-Architected Framework Best Practice Extractor (Fixed Version)
Extract specific best practices from AWS Well-Architected PDFs with proper zero-padding
"""

import pdfplumber
import os
import sys

def extract_wa_bp_content(pdf_path, pillar_prefix, section, bp_number):
    """
    Extract specific best practice content from PDF
    
    Args:
        pdf_path: Path to the PDF file
        pillar_prefix: Pillar prefix (OPS, SEC, REL, etc.)
        section: Section number (as string)
        bp_number: Best practice number (as string)
        
    Returns:
        Extracted content as string or None if not found
    """
    bp_id = f"{pillar_prefix}{int(section):02d}-BP{int(bp_number):02d}"
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num in range(len(pdf.pages)):
            page = pdf.pages[page_num]
            page_text = page.extract_text()
            
            if page_text and bp_id in page_text:
                lines = page_text.split('\n')
                content = []
                capture = False
                
                for i, line in enumerate(lines):
                    if bp_id in line and not capture:
                        capture = True
                        content.append(line)
                        continue
                    
                    if capture:
                        # Stop at next BP or next section
                        next_bp_num = str(int(bp_number) + 1).zfill(2)
                        next_bp = f"{pillar_prefix}{int(section):02d}-BP{next_bp_num}"
                        next_section = f"{pillar_prefix}{str(int(section) + 1).zfill(2)}-"
                        
                        if (next_bp in line and bp_id not in line) or (next_section in line and bp_id not in line):
                            break
                            
                        content.append(line)
                
                if content:
                    # Check next pages for continuation
                    for next_page_num in range(page_num + 1, min(page_num + 5, len(pdf.pages))):
                        next_page = pdf.pages[next_page_num]
                        next_page_text = next_page.extract_text()
                        
                        if next_page_text:
                            next_lines = next_page_text.split('\n')
                            for line in next_lines:
                                next_bp_num = str(int(bp_number) + 1).zfill(2)
                                next_bp = f"{pillar_prefix}{int(section):02d}-BP{next_bp_num}"
                                next_section = f"{pillar_prefix}{str(int(section) + 1).zfill(2)}-"
                                
                                if next_bp in line or next_section in line:
                                    return '\n'.join(content)
                                    
                                content.append(line)
                        else:
                            break
                    
                    return '\n'.join(content)
    
    return None

def create_markdown_file(content, bp_id, output_dir):
    """Create markdown file with extracted content"""
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, f"{bp_id}.md")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# {bp_id}\n\n")
        f.write(content)

def get_pillar_info(pillar_prefix):
    """Get pillar information"""
    pillar_map = {
        'OPS': {'pdf': 'docs/doc_ops.pdf', 'name': 'operational_excellence_pillar'},
        'SEC': {'pdf': 'docs/doc_sec.pdf', 'name': 'security_pillar'},
        'REL': {'pdf': 'docs/doc_rel.pdf', 'name': 'reliability_pillar'},
        'PERF': {'pdf': 'docs/doc_perf.pdf', 'name': 'performance_efficiency_pillar'},
        'COST': {'pdf': 'docs/doc_cost.pdf', 'name': 'cost_optimization_pillar'},
        'SUS': {'pdf': 'docs/doc_sus.pdf', 'name': 'sustainability_pillar'}
    }
    return pillar_map.get(pillar_prefix)

def main():
    if len(sys.argv) != 4:
        print("Usage: python3 extract_wa_bp_fixed.py <PILLAR> <SECTION> <BP_NUMBER>")
        print("Example: python3 extract_wa_bp_fixed.py REL 01 01")
        sys.exit(1)
    
    pillar_prefix = sys.argv[1].upper()
    section = sys.argv[2]
    bp_number = sys.argv[3]
    
    pillar_info = get_pillar_info(pillar_prefix)
    if not pillar_info:
        print(f"Unknown pillar: {pillar_prefix}")
        sys.exit(1)
    
    pdf_path = pillar_info['pdf']
    if not os.path.exists(pdf_path):
        print(f"PDF file not found: {pdf_path}")
        sys.exit(1)
    
    bp_id = f"{pillar_prefix}{int(section):02d}-BP{int(bp_number):02d}"
    
    # Extract content
    content = extract_wa_bp_content(pdf_path, pillar_prefix, section, bp_number)
    
    if content:
        # Create markdown file
        prepare_dir = "prepare"
        create_markdown_file(content, bp_id, prepare_dir)
        print(f"Created markdown file for {bp_id}")
        
        # Create directory structure for checklist with proper zero-padding
        checklist_dir = f"lenses/aws_well-architected_framework/{pillar_info['name']}/{pillar_prefix}{int(section):02d}"
        os.makedirs(checklist_dir, exist_ok=True)
        print(f"Created directory structure: {checklist_dir}")
        print(f"Next: Create checklist for {bp_id} using AI assistance")
    else:
        print(f"Could not find content for {bp_id}")

if __name__ == "__main__":
    main()
