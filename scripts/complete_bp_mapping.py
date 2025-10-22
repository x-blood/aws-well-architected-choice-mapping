#!/usr/bin/env python3
"""
Complete BP to Choice ID mapping generator
全てのBPを含む単一のJSONファイルを生成（マッチしないものは空値）
"""

import json
import re
import boto3
from pathlib import Path

def load_mapping_urls():
    mapping_file = Path(__file__).parent.parent / "docs" / "mapping_url.json"
    with open(mapping_file, 'r') as f:
        return json.load(f)

def extract_choice_id_from_url(url):
    if not url:
        return None
    match = re.search(r'/([^/]+)\.html$', url)
    return match.group(1) if match else None

def get_all_wellarchitected_choices(workload_id, region='ap-northeast-1', profile='xblood'):
    session = boto3.Session(profile_name=profile)
    client = session.client('wellarchitected', region_name=region)
    
    choices_data = {}
    pillars = ['operationalExcellence', 'security', 'reliability', 'performance', 'costOptimization', 'sustainability']
    
    for pillar in pillars:
        try:
            response = client.list_answers(
                WorkloadId=workload_id,
                LensAlias='wellarchitected',
                PillarId=pillar
            )
            
            for answer in response['AnswerSummaries']:
                for choice in answer['Choices']:
                    choice_id = choice['ChoiceId']
                    if not choice_id.endswith('_no'):
                        choices_data[choice_id] = {
                            'pillar': pillar,
                            'question_id': answer['QuestionId'],
                            'title': choice['Title'],
                            'description': choice['Description']
                        }
        except Exception as e:
            print(f"Error fetching {pillar}: {e}")
    
    return choices_data

def create_complete_mapping():
    url_mappings = load_mapping_urls()
    workload_id = "851425279fe2b164e39d1533ddfc0981"
    choices_data = get_all_wellarchitected_choices(workload_id)
    
    complete_mapping = {}
    
    for bp_id, url in url_mappings.items():
        choice_id = extract_choice_id_from_url(url)
        
        if choice_id and choice_id in choices_data:
            complete_mapping[bp_id] = {
                'choice_id': choice_id,
                'pillar': choices_data[choice_id]['pillar'],
                'question_id': choices_data[choice_id]['question_id'],
                'title': choices_data[choice_id]['title'],
                'url': url
            }
        else:
            complete_mapping[bp_id] = {
                'choice_id': '',
                'pillar': '',
                'question_id': '',
                'title': '',
                'url': url
            }
    
    return complete_mapping

def main():
    print("Creating complete BP to Choice ID mapping...")
    
    mapping = create_complete_mapping()
    
    output_file = Path(__file__).parent.parent / "docs" / "bp_choice_mapping.json"
    with open(output_file, 'w') as f:
        json.dump(mapping, f, indent=2, ensure_ascii=False)
    
    matched = sum(1 for v in mapping.values() if v['choice_id'])
    total = len(mapping)
    
    print(f"Complete mapping created:")
    print(f"  Total BPs: {total}")
    print(f"  Matched: {matched}")
    print(f"  Empty: {total - matched}")
    print(f"  Output: {output_file}")

if __name__ == "__main__":
    main()
