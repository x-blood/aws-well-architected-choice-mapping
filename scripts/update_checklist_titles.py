#!/usr/bin/env python3
"""
AWS Well-Architected チェックリストのタイトルと内容を公式ドキュメントに基づいて更新するスクリプト

このスクリプトは、MCPサーバーから取得した公式タイトルを使用して、
既存のチェックリストファイルのタイトルを更新します。
"""

import os
import json
from pathlib import Path

# 公式タイトルマッピング（MCPサーバーから取得した情報に基づく）
OFFICIAL_TITLES = {
    # Operational Excellence
    "OPS01-BP01": "外部顧客のニーズを評価する",
    "OPS01-BP02": "内部顧客のニーズを評価する",
    "OPS01-BP03": "ガバナンス要件を評価する",
    "OPS01-BP04": "コンプライアンス要件を評価する",
    "OPS01-BP05": "脅威の状況を評価する",
    "OPS01-BP06": "トレードオフを評価する",
    "OPS01-BP07": "利益とリスクを管理する",
    
    # Cost Optimization
    "COST01-BP01": "コスト最適化の所有権を設定する",
    "COST02-BP01": "組織要件に基づいてポリシーを策定する",
    "COST02-BP02": "目標とターゲットを実装する",
    "COST02-BP03": "アカウント構造を実装する",
    "COST02-BP04": "グループとロールを実装する",
    "COST02-BP05": "コストコントロールを実装する",
    "COST02-BP06": "プロジェクトライフサイクルを追跡する",
    
    # Reliability
    "REL01-BP01": "サービスクォータと制約を認識する",
    "REL02-BP01": "ワークロードのパブリックエンドポイントに高可用性ネットワーク接続を使用する",
    "REL02-BP02": "クラウドとオンプレミス環境のプライベートネットワーク間に冗長接続をプロビジョニングする",
    "REL02-BP03": "IPサブネット割り当てが拡張と可用性を考慮していることを確認する",
    "REL02-BP04": "多対多メッシュよりもハブアンドスポークトポロジを優先する",
    "REL02-BP05": "接続されているすべてのプライベートアドレス空間でプライベートIPアドレス範囲が重複しないようにする",
    
    # Performance Efficiency
    "PERF01-BP01": "利用可能なクラウドサービスと機能について学び、理解する",
    
    # Sustainability
    "SUS01-BP01": "ビジネス要件と持続可能性の目標の両方に基づいてリージョンを選択する",
    "SUS02-BP01": "ユーザー負荷に合わせてインフラストラクチャをスケーリングする",
    "SUS02-BP02": "SLAを持続可能性の目標に合わせる",
    "SUS02-BP03": "未使用アセットの作成とメンテナンスを停止する",
    "SUS02-BP04": "ユーザーの場所に対してワークロードの地理的配置を最適化する",
    "SUS02-BP05": "実行されるアクティビティに対してチームメンバーのリソースを最適化する",
}

def get_current_title(file_path):
    """ファイルから現在のタイトルを取得"""
    with open(file_path, 'r', encoding='utf-8') as f:
        first_line = f.readline().strip()
        if first_line.startswith('# '):
            # "# BP_ID タイトル - チェックリスト" の形式から BP_ID とタイトルを抽出
            parts = first_line[2:].split(' - チェックリスト')[0].split(' ', 1)
            if len(parts) == 2:
                return parts[0], parts[1]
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
    base_dir = Path("/home/xblood/tech/my/aws-well-architected-best-practices-checklist/lenses/aws_well-architected_framework")
    
    updated_count = 0
    skipped_count = 0
    error_count = 0
    
    # 全チェックリストファイルを処理
    for checklist_file in base_dir.rglob("*_checklist.md"):
        # ファイル名からBP IDを抽出
        bp_id = checklist_file.stem.replace('_checklist', '')
        
        # 公式タイトルがマッピングに存在するか確認
        if bp_id in OFFICIAL_TITLES:
            try:
                if update_title_if_needed(checklist_file, bp_id, OFFICIAL_TITLES[bp_id]):
                    updated_count += 1
                else:
                    skipped_count += 1
            except Exception as e:
                print(f"エラー: {checklist_file} の処理中にエラーが発生しました: {e}")
                error_count += 1
    
    print(f"\n完了: {updated_count} ファイル更新, {skipped_count} ファイルスキップ, {error_count} エラー")

if __name__ == "__main__":
    main()

