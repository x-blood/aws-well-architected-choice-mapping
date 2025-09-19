#!/usr/bin/env python3
"""
Directory Cleanup Script
Remove non-zero-padded directories and ensure consistent naming
"""

import os
import shutil
import glob

def cleanup_pillar_directories():
    """Clean up non-zero-padded directories across all pillars"""
    
    pillar_paths = {
        'operational_excellence_pillar': 'OPS',
        'security_pillar': 'SEC', 
        'reliability_pillar': 'REL',
        'performance_efficiency_pillar': 'PERF',
        'cost_optimization_pillar': 'COST',
        'sustainability_pillar': 'SUS'
    }
    
    base_path = 'lenses/aws_well-architected_framework'
    
    for pillar_dir, prefix in pillar_paths.items():
        pillar_path = os.path.join(base_path, pillar_dir)
        
        if not os.path.exists(pillar_path):
            continue
            
        print(f"Cleaning up {pillar_dir}...")
        
        # Find non-zero-padded directories (e.g., OPS1, SEC2, REL3, etc.)
        for i in range(1, 20):  # Check up to 19 (covers all current sections)
            non_padded_dir = os.path.join(pillar_path, f"{prefix}{i}")
            padded_dir = os.path.join(pillar_path, f"{prefix}{i:02d}")
            
            if os.path.exists(non_padded_dir):
                print(f"  Found non-zero-padded directory: {prefix}{i}")
                
                # If padded directory exists, merge files
                if os.path.exists(padded_dir):
                    print(f"  Merging files from {prefix}{i} to {prefix}{i:02d}")
                    
                    # Move files from non-padded to padded directory
                    for file_path in glob.glob(os.path.join(non_padded_dir, "*")):
                        filename = os.path.basename(file_path)
                        dest_path = os.path.join(padded_dir, filename)
                        
                        if not os.path.exists(dest_path):
                            shutil.move(file_path, dest_path)
                            print(f"    Moved: {filename}")
                        else:
                            print(f"    Skipped (exists): {filename}")
                
                # Remove non-padded directory
                shutil.rmtree(non_padded_dir)
                print(f"  Removed: {prefix}{i}")

def main():
    """Main function"""
    print("Starting directory cleanup...")
    cleanup_pillar_directories()
    print("Directory cleanup completed!")
    
    # Show final directory structure
    print("\nFinal directory structure:")
    base_path = 'lenses/aws_well-architected_framework'
    
    for root, dirs, files in os.walk(base_path):
        level = root.replace(base_path, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        
        # Only show directories that match pillar section pattern
        subindent = ' ' * 2 * (level + 1)
        for d in sorted(dirs):
            if any(d.startswith(prefix) for prefix in ['OPS', 'SEC', 'REL', 'PERF', 'COST', 'SUS']):
                print(f"{subindent}{d}/")

if __name__ == "__main__":
    main()
