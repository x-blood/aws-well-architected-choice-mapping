#!/usr/bin/env python3
"""
全252ファイルのチェックリストタイトルを公式ドキュメントに基づいて一括更新するスクリプト
"""

import json
import os
import re
from pathlib import Path

def load_title_mapping():
    """公式タイトルマッピングを読み込み"""
    with open("scripts/complete_bp_titles_mapping.json", "r", encoding="utf-8") as f:
        return json.load(f)

def get_current_title(file_path):
    """ファイルから現在のタイトルを取得"""
    with open(file_path, 'r', encoding='utf-8') as f:
        first_line = f.readline().strip()
        if first_line.startswith('# '):
            # "# BP_ID タイトル - チェックリスト" の形式から BP_ID とタイトルを抽出
            match = re.match(r'# ([\w-]+) (.+?) - チェックリスト', first_line)
            if match:
                return match.group(1), match.group(2)
    return None, None

def update_title_if_needed(file_path, bp_id, official_title):
    """必要に応じてファイルのタイトルを更新"""
    current_bp_id, current_title = get_current_title(file_path)
    
    if current_bp_id != bp_id:
        print(f"警告: {file_path} のBP IDが一致しません: {current_bp_id} != {bp_id}")
        return False
    
    if current_title == official_title:
        print(f"スキップ: {bp_id} - タイトルは既に正しいです")
        return False
    
    # ファイルを読み込み
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # タイトル行を置換
    old_title_line = f"# {bp_id} {current_title} - チェックリスト"
    new_title_line = f"# {bp_id} {official_title} - チェックリスト"
    
    if old_title_line in content:
        new_content = content.replace(old_title_line, new_title_line, 1)
        
        # ファイルに書き込み
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"更新: {bp_id}")
        print(f"  旧: {current_title}")
        print(f"  新: {official_title}")
        return True
    else:
        print(f"警告: {file_path} で旧タイトル行が見つかりません")
        return False

def main():
    """メイン処理"""
    base_dir = Path("lenses/aws_well-architected_framework")
    
    # 公式タイトルマッピングを読み込み
    title_mapping = load_title_mapping()
    
    updated_count = 0
    skipped_count = 0
    error_count = 0
    not_found_count = 0
    
    print("全チェックリストファイルのタイトル更新を開始します...")
    print("=" * 80)
    
    # 全チェックリストファイルを処理
    for checklist_file in sorted(base_dir.rglob("*_checklist.md")):
        # ファイル名からBP IDを抽出
        bp_id = checklist_file.stem.replace('_checklist', '')
        
        # 公式タイトルがマッピングに存在するか確認
        if bp_id in title_mapping:
            try:
                if update_title_if_needed(checklist_file, bp_id, title_mapping[bp_id]):
                    updated_count += 1
                else:
                    skipped_count += 1
            except Exception as e:
                print(f"エラー: {checklist_file} の処理中にエラーが発生しました: {e}")
                error_count += 1
        else:
            print(f"未発見: {bp_id} - マッピングに存在しません")
            not_found_count += 1
    
    print("=" * 80)
    print(f"完了: {updated_count} ファイル更新, {skipped_count} ファイルスキップ, {error_count} エラー, {not_found_count} 未発見")
    print(f"総ファイル数: {updated_count + skipped_count + error_count + not_found_count}")

if __name__ == "__main__":
    main()
