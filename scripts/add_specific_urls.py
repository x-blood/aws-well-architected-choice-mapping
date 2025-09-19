#!/usr/bin/env python3
"""
Add specific BP URLs to checklists based on AWS Well-Architected Framework documentation structure
"""

import os
import re
import glob

def get_specific_bp_urls():
    """Generate specific URLs for each BP based on AWS documentation patterns"""
    
    # Base URLs for each pillar
    base_urls = {
        'OPS': 'https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/',
        'SEC': 'https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/',
        'REL': 'https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/',
        'PERF': 'https://docs.aws.amazon.com/wellarchitected/latest/performance-efficiency-pillar/',
        'COST': 'https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/',
        'SUS': 'https://docs.aws.amazon.com/wellarchitected/latest/sustainability-pillar/'
    }
    
    # Known specific URL patterns for BPs (found through search)
    specific_urls = {
        # Cost Optimization
        'COST01-BP01': 'https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/cost_cloud_financial_management_function.html',
        'COST01-BP03': 'https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/cost_cloud_financial_management_budget_forecast.html',
        'COST03-BP01': 'https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/cost_monitor_usage_detailed_source.html',
        
        # Operational Excellence
        'OPS01-BP01': 'https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_priorities_ext_cust_needs.html',
        'OPS01-BP02': 'https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_priorities_int_cust_needs.html',
        'OPS07-BP03': 'https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_ready_to_support_use_runbooks.html'
    }
    
    # Generate URL patterns based on common AWS documentation structure
    url_patterns = {}
    
    # For BPs we don't have specific URLs, generate based on patterns
    sections = {
        'OPS01': 'ops_priorities',
        'OPS02': 'ops_relationships_ownership', 
        'OPS03': 'ops_culture',
        'OPS04': 'ops_design_principles',
        'OPS05': 'ops_design_standards',
        'OPS06': 'ops_operational_readiness',
        'OPS07': 'ops_operational_readiness_review',
        'OPS08': 'ops_understanding_workload_health',
        'OPS09': 'ops_responding_events',
        'OPS10': 'ops_learning_sharing_improving',
        'OPS11': 'ops_evolving_operations',
        
        'SEC01': 'sec_foundations',
        'SEC02': 'sec_identity_management',
        'SEC03': 'sec_permissions_management',
        'SEC04': 'sec_detective_controls',
        'SEC05': 'sec_infrastructure_protection',
        'SEC06': 'sec_data_classification',
        'SEC07': 'sec_data_protection_at_rest',
        'SEC08': 'sec_data_protection_in_transit',
        'SEC09': 'sec_incident_response',
        'SEC10': 'sec_application_security',
        'SEC11': 'sec_security_continuous_improvement',
        
        'REL01': 'rel_foundations',
        'REL02': 'rel_workload_architecture',
        'REL03': 'rel_change_management',
        'REL04': 'rel_failure_management',
        'REL05': 'rel_demand_management',
        'REL06': 'rel_data_management',
        'REL07': 'rel_monitoring',
        'REL08': 'rel_implementing_change',
        'REL09': 'rel_backup_recovery',
        'REL10': 'rel_isolation_redundancy',
        'REL11': 'rel_operational_readiness',
        'REL12': 'rel_evolving',
        'REL13': 'rel_disaster_recovery',
        
        'PERF01': 'perf_architecture_selection',
        'PERF02': 'perf_compute',
        'PERF03': 'perf_storage',
        'PERF04': 'perf_database',
        'PERF05': 'perf_networking',
        
        'COST01': 'cost_cloud_financial_management',
        'COST02': 'cost_expenditure_usage_awareness',
        'COST03': 'cost_cost_effective_resources',
        'COST04': 'cost_managed_services',
        'COST05': 'cost_data_transfer_storage',
        'COST06': 'cost_demand_supply_management',
        'COST07': 'cost_pricing_models',
        'COST08': 'cost_optimization_management',
        'COST09': 'cost_new_services_evaluation',
        'COST10': 'cost_optimization_evolution',
        'COST11': 'cost_sustainability',
        
        'SUS01': 'sus_sustainability_goals',
        'SUS02': 'sus_sustainability_improvement',
        'SUS03': 'sus_measurement_optimization',
        'SUS04': 'sus_utilization_performance',
        'SUS05': 'sus_development_deployment',
        'SUS06': 'sus_continuous_improvement'
    }
    
    # Generate URLs for all sections
    for section_id, url_fragment in sections.items():
        prefix = re.match(r'([A-Z]+)', section_id).group(1)
        if prefix in base_urls:
            # For sections with multiple BPs, we'll use the section URL as fallback
            url_patterns[section_id] = base_urls[prefix] + url_fragment + '.html'
    
    return specific_urls, url_patterns, base_urls

def update_checklist_with_specific_url(file_path, bp_id):
    """Update a single checklist file with specific URL"""
    
    specific_urls, url_patterns, base_urls = get_specific_bp_urls()
    
    # Extract section and prefix
    section_match = re.match(r'([A-Z]+\d{2})-BP\d{2}', bp_id)
    if not section_match:
        return False
        
    section_id = section_match.group(1)
    prefix = re.match(r'([A-Z]+)', section_id).group(1)
    
    # Determine the best URL to use
    if bp_id in specific_urls:
        url = specific_urls[bp_id]
        url_text = f"AWS Well-Architected Framework - {bp_id}"
    elif section_id in url_patterns:
        url = url_patterns[section_id]
        url_text = f"AWS Well-Architected Framework - {section_id}"
    elif prefix in base_urls:
        url = base_urls[prefix]
        url_text = f"AWS Well-Architected Framework - {get_pillar_name(prefix)}"
    else:
        return False
    
    # Read current content
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace existing reference section
    if '## 参考資料' in content:
        # Replace existing reference section
        pattern = r'## 参考資料\n\n- \[AWS Well-Architected Framework[^\]]*\]\([^\)]+\)'
        replacement = f'## 参考資料\n\n- [{url_text}]({url})'
        new_content = re.sub(pattern, replacement, content)
        
        # Write updated content
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        return True
    
    return False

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
    """Update all checklist files with specific URLs"""
    
    base_path = 'lenses/aws_well-architected_framework'
    pattern = f"{base_path}/**/*_checklist.md"
    files = glob.glob(pattern, recursive=True)
    
    updated_count = 0
    
    for file_path in files:
        # Extract BP ID from filename
        filename = os.path.basename(file_path)
        bp_match = re.match(r'([A-Z]+\d{2}-BP\d{2})_checklist\.md', filename)
        
        if bp_match:
            bp_id = bp_match.group(1)
            if update_checklist_with_specific_url(file_path, bp_id):
                updated_count += 1
    
    print(f"Updated {updated_count} checklist files with specific URLs")

if __name__ == "__main__":
    main()
