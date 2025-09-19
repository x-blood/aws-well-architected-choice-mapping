#!/usr/bin/env python3
"""
Best Practice Checklist Creator
Create BP checklists with proper zero-padding and prevent directory naming issues
"""

import os

def create_bp_checklist(pillar_name, section_id, bp_number, title, items):
    """
    Create a single BP checklist with proper zero-padding
    
    Args:
        pillar_name: Name of the pillar directory (e.g., 'operational_excellence_pillar')
        section_id: Section ID with zero-padding (e.g., 'OPS04')
        bp_number: BP number (1-based)
        title: BP title
        items: List of checklist items
    """
    # Ensure proper zero-padding
    bp_id = f"{section_id}-BP{bp_number:02d}"
    
    # Create directory path with proper zero-padding
    dir_path = f"lenses/aws_well-architected_framework/{pillar_name}/{section_id}"
    file_path = f"{dir_path}/{bp_id}_checklist.md"
    
    # Create directory if it doesn't exist
    os.makedirs(dir_path, exist_ok=True)
    
    # Create the checklist file
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(f"# {bp_id} {title} - チェックリスト\n\n")
        f.write(f"## {title}の実装\n\n")
        for item in items:
            f.write(f"- [ ] {item}\n")
    
    return file_path

def create_section_bps(pillar_name, section_id, bps_data):
    """
    Create all BPs for a section
    
    Args:
        pillar_name: Name of the pillar directory
        section_id: Section ID with zero-padding (e.g., 'OPS04')
        bps_data: List of tuples (title, items)
    """
    created_files = []
    
    for i, (title, items) in enumerate(bps_data, 1):
        file_path = create_bp_checklist(pillar_name, section_id, i, title, items)
        created_files.append(file_path)
    
    return created_files

def main():
    """Main function for testing"""
    # Example usage
    test_bps = [
        ('テスト項目1', ['テスト内容1', 'テスト内容2']),
        ('テスト項目2', ['テスト内容3', 'テスト内容4'])
    ]
    
    files = create_section_bps('operational_excellence_pillar', 'OPS99', test_bps)
    print(f"Created test files: {files}")
    
    # Clean up test files
    for file_path in files:
        if os.path.exists(file_path):
            os.remove(file_path)
    
    # Remove test directory
    test_dir = "lenses/aws_well-architected_framework/operational_excellence_pillar/OPS99"
    if os.path.exists(test_dir):
        os.rmdir(test_dir)
    
    print("Test completed and cleaned up")

if __name__ == "__main__":
    main()
