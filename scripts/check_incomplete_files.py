#!/usr/bin/env python3
"""
不完全なチェックリストファイルを検出するスクリプト
"""
import os
import re
from pathlib import Path

def check_file(filepath):
    """ファイルの完全性をチェック"""
    issues = []
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        lines = content.split('\n')
    
    # 1. ファイルが短すぎる（10行未満）
    if len(lines) < 10:
        issues.append(f"短すぎる: {len(lines)}行")
    
    # 2. 文が途中で切れているパターンを検出
    last_line = lines[-1] if lines else ""
    second_last = lines[-2] if len(lines) > 1 else ""
    
    # 最後の行が空でない場合、不完全な可能性がある
    if last_line.strip() and not last_line.strip().endswith(('。', '）', ')', 'す', 'る', 'い', 'た', 'ん', 'で')):
        if not last_line.startswith('#') and not last_line.startswith('-'):
            issues.append(f"文が途中で切れている可能性: '{last_line.strip()}'")
    
    # 3. 実装手順が「ベストプラクティスを実装する」だけの場合
    if '- [ ] ベストプラクティスを実装する' in content and content.count('- [ ]') == 1:
        issues.append("実装手順が不十分（「ベストプラクティスを実装する」のみ）")
    
    # 4. チェックリスト項目が全くない
    if '- [ ]' not in content:
        issues.append("チェックリスト項目が存在しない")
    
    return issues

def main():
    lenses_dir = Path('/home/xblood/tech/my/aws-well-architected-best-practices-checklist/lenses')
    
    all_issues = {}
    
    # すべてのチェックリストファイルを検索
    for filepath in lenses_dir.rglob('*_checklist.md'):
        issues = check_file(filepath)
        if issues:
            rel_path = filepath.relative_to(lenses_dir)
            all_issues[str(rel_path)] = issues
    
    # 結果を出力
    if all_issues:
        print(f"問題が見つかったファイル数: {len(all_issues)}")
        print("\n" + "="*80)
        
        # ピラーごとにグループ化
        pillars = {}
        for file_path, issues in sorted(all_issues.items()):
            pillar = file_path.split('/')[1]  # pillar名を取得
            if pillar not in pillars:
                pillars[pillar] = []
            pillars[pillar].append((file_path, issues))
        
        for pillar, files in sorted(pillars.items()):
            print(f"\n### {pillar} ({len(files)}ファイル)")
            for file_path, issues in files:
                print(f"\n{file_path}:")
                for issue in issues:
                    print(f"  - {issue}")
    else:
        print("問題のあるファイルは見つかりませんでした。")

if __name__ == '__main__':
    main()


