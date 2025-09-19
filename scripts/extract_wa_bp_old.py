#!/usr/bin/env python3
"""
AWS Well-Architected Framework Best Practice Extractor
Supports multiple pillars: OPS (Operational Excellence), SEC (Security), etc.
"""

import pdfplumber
import os
import sys

def extract_wa_bp_content(pdf_path, pillar_prefix, section, bp_number):
    """
    Extract specific Well-Architected best practice content from PDF
    
    Args:
        pdf_path: Path to the PDF file
        pillar_prefix: Pillar prefix (e.g., "OPS", "SEC", "REL", "PERF", "COST", "SUS")
        section: Section number (e.g., "01", "02", "03")
        bp_number: Best practice number (e.g., "01", "02", "03")
    
    Returns:
        Extracted content as string or None if not found
    """
    bp_id = f"{pillar_prefix}{section:02d}-BP{bp_number:02d}"
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num in range(len(pdf.pages)):
            page = pdf.pages[page_num]
            page_text = page.extract_text()
            
            if page_text and bp_id in page_text and 'Implementation guidance' in page_text:
                lines = page_text.split('\n')
                content = []
                capture = False
                
                for line in lines:
                    # Start capturing when we find the BP section
                    if bp_id in line and len(line) > 30:
                        capture = True
                    
                    if capture:
                        content.append(line)
                        # Stop at next BP or next section
                        next_bp_num = str(int(bp_number) + 1).zfill(2)
                        next_bp = f"{pillar_prefix}{section:02d}-BP{next_bp_num}"
                        next_section = f"{pillar_prefix}{str(int(section) + 1).zfill(2)}-"
                        
                        if (next_bp in line and bp_id not in line) or (next_section in line and bp_id not in line):
                            content.pop()
                            break
                
                # Check next page if needed
                if capture and page_num + 1 < len(pdf.pages):
                    next_page = pdf.pages[page_num + 1]
                    next_page_text = next_page.extract_text()
                    if next_page_text:
                        next_lines = next_page_text.split('\n')
                        for line in next_lines:
                            next_bp_num = str(int(bp_number) + 1).zfill(2)
                            next_bp = f"{pillar_prefix}{section:02d}-BP{next_bp_num}"
                            next_section = f"{pillar_prefix}{str(int(section) + 1).zfill(2)}-"
                            
                            if next_bp in line or next_section in line:
                                break
                            content.append(line)
                
                return '\n'.join(content)
    
    return None

def get_pillar_info(pillar_prefix):
    """Get pillar-specific information"""
    pillar_map = {
        'OPS': {
            'name': 'operational_excellence_pillar',
            'japanese_name': '運用上の優秀性',
            'pdf_file': 'doc_ops.pdf'
        },
        'SEC': {
            'name': 'security_pillar', 
            'japanese_name': 'セキュリティ',
            'pdf_file': 'doc_sec.pdf'
        },
        'REL': {
            'name': 'reliability_pillar',
            'japanese_name': '信頼性',
            'pdf_file': 'doc_rel.pdf'
        },
        'PERF': {
            'name': 'performance_efficiency_pillar',
            'japanese_name': 'パフォーマンス効率性',
            'pdf_file': 'doc_perf.pdf'
        },
        'COST': {
            'name': 'cost_optimization_pillar',
            'japanese_name': 'コスト最適化',
            'pdf_file': 'doc_cost.pdf'
        },
        'SUS': {
            'name': 'sustainability_pillar',
            'japanese_name': '持続可能性',
            'pdf_file': 'doc_sus.pdf'
        }
    }
    
    return pillar_map.get(pillar_prefix, {
        'name': f'{pillar_prefix.lower()}_pillar',
        'japanese_name': pillar_prefix,
        'pdf_file': f'doc_{pillar_prefix.lower()}.pdf'
    })

def create_markdown_file(content, bp_id, output_dir):
    """Create markdown file from extracted content"""
    if not content:
        return False
    
    # Parse content to extract sections
    lines = content.split('\n')
    title = ""
    description = ""
    desired_outcome = []
    common_antipatterns = []
    benefits = ""
    risk_level = ""
    implementation_guidance = []
    resources = []
    
    current_section = None
    
    for line in lines:
        line = line.strip()
        
        if bp_id in line and len(line) > 30:
            title = line
        elif line.startswith('Desired outcome'):
            current_section = 'desired_outcome'
        elif line.startswith('Common anti-patterns'):
            current_section = 'antipatterns'
        elif line.startswith('Benefits of establishing'):
            current_section = 'benefits'
        elif line.startswith('Level of risk exposed'):
            current_section = 'risk'
        elif line.startswith('Implementation guidance'):
            current_section = 'implementation'
        elif line.startswith('Resources'):
            current_section = 'resources'
        elif current_section == 'desired_outcome' and line.startswith('•'):
            desired_outcome.append(line)
        elif current_section == 'antipatterns' and line.startswith('•'):
            common_antipatterns.append(line)
        elif current_section == 'benefits' and line and not line.startswith('Level of risk'):
            benefits += line + " "
        elif current_section == 'risk' and ('High' in line or 'Medium' in line or 'Low' in line):
            risk_level = line.split(':')[-1].strip() if ':' in line else line
        elif current_section == 'implementation' and line and not line.startswith('Resources'):
            implementation_guidance.append(line)
        elif current_section == 'resources' and line.startswith('•'):
            resources.append(line)
    
    # Create markdown content
    md_content = f"# {title}\n\n"
    
    if description:
        md_content += f"{description}\n\n"
    
    if desired_outcome:
        md_content += "## Desired outcome:\n\n"
        for item in desired_outcome:
            md_content += f"{item}\n"
        md_content += "\n"
    
    if common_antipatterns:
        md_content += "## Common anti-patterns:\n\n"
        for item in common_antipatterns:
            md_content += f"{item}\n"
        md_content += "\n"
    
    if benefits:
        md_content += "## Benefits of establishing this best practice:\n"
        md_content += f"{benefits.strip()}\n\n"
    
    if risk_level:
        md_content += "## Level of risk exposed if this best practice is not established:\n"
        md_content += f"{risk_level}\n\n"
    
    if implementation_guidance:
        md_content += "## Implementation guidance\n\n"
        for item in implementation_guidance:
            if item.startswith('•'):
                md_content += f"{item}\n"
            else:
                md_content += f"{item}\n"
        md_content += "\n"
    
    if resources:
        md_content += "## Resources\n\n"
        md_content += "**Related best practices:**\n"
        for item in resources:
            md_content += f"{item}\n"
    
    # Write to file
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, f"{bp_id}.md")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    return True

def main():
    """Main execution function"""
    if len(sys.argv) < 4:
        print("Usage: python extract_wa_bp.py <pillar_prefix> <section> <bp_number>")
        print("       python extract_wa_bp.py <pdf_path> <pillar_prefix> <section> <bp_number>")
        print("Examples:")
        print("  python extract_wa_bp.py OPS 01 01")
        print("  python extract_wa_bp.py SEC 01 01") 
        print("  python extract_wa_bp.py docs/doc_ops.pdf OPS 01 01")
        sys.exit(1)
    
    # Handle both old and new argument formats
    if len(sys.argv) == 4:
        # New format: pillar_prefix section bp_number
        pillar_prefix = sys.argv[1]
        section = sys.argv[2]
        bp_number = sys.argv[3]
        pillar_info = get_pillar_info(pillar_prefix)
        pdf_path = f"docs/{pillar_info['pdf_file']}"
    else:
        # Old format: pdf_path pillar_prefix section bp_number
        pdf_path = sys.argv[1]
        pillar_prefix = sys.argv[2]
        section = sys.argv[3]
        bp_number = sys.argv[4]
        pillar_info = get_pillar_info(pillar_prefix)
    
    bp_id = f"{pillar_prefix}{section:02d}-BP{bp_number:02d}"
    
    # Extract content
    content = extract_wa_bp_content(pdf_path, pillar_prefix, section, bp_number)
    
    if content:
        # Create markdown file
        prepare_dir = "prepare"
        create_markdown_file(content, bp_id, prepare_dir)
        print(f"Created markdown file for {bp_id}")
        
        # Create directory structure for checklist
        checklist_dir = f"lenses/aws_well-architected_framework/{pillar_info['name']}/{pillar_prefix}{section:02d}"
        os.makedirs(checklist_dir, exist_ok=True)
        print(f"Created directory structure: {checklist_dir}")
        print(f"Next: Create checklist for {bp_id} using AI assistance")
    else:
        print(f"Could not find content for {bp_id}")

if __name__ == "__main__":
    main()
