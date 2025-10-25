#!/usr/bin/env python3
"""
公式ドキュメントからBPタイトルを抽出するスクリプト

このスクリプトは、各セクションページから全BPのタイトルを抽出し、
日本語訳とともにマッピングファイルを生成します。
"""

import re
import json

# 手動で収集したBPタイトル（MCPサーバーから取得）
BP_TITLES_EN = {
    # Operational Excellence - OPS01
    "OPS01-BP01": "Evaluate external customer needs",
    "OPS01-BP02": "Evaluate internal customer needs",
    "OPS01-BP03": "Evaluate governance requirements",
    "OPS01-BP04": "Evaluate compliance requirements",
    "OPS01-BP05": "Evaluate threat landscape",
    "OPS01-BP06": "Evaluate tradeoffs while managing benefits and risks",
    
    # Cost Optimization - COST03
    "COST03-BP01": "Configure detailed information sources",
    "COST03-BP02": "Add organization information to cost and usage",
    "COST03-BP03": "Identify cost attribution categories",
    "COST03-BP04": "Establish organization metrics",
    "COST03-BP05": "Configure billing and cost management tools",
    "COST03-BP06": "Allocate costs based on workload metrics",
    
    # Reliability - REL02
    "REL02-BP01": "Use highly available network connectivity for your workload public endpoints",
    "REL02-BP02": "Provision redundant connectivity between private networks in the cloud and on-premises environments",
    "REL02-BP03": "Ensure IP subnet allocation accounts for expansion and availability",
    "REL02-BP04": "Prefer hub-and-spoke topologies over many-to-many mesh",
    "REL02-BP05": "Enforce non-overlapping private IP address ranges in all private address spaces where they are connected",
}

# 日本語訳マッピング
BP_TITLES_JA = {
    # Operational Excellence - OPS01
    "OPS01-BP01": "外部顧客のニーズを評価する",
    "OPS01-BP02": "内部顧客のニーズを評価する",
    "OPS01-BP03": "ガバナンス要件を評価する",
    "OPS01-BP04": "コンプライアンス要件を評価する",
    "OPS01-BP05": "脅威の状況を評価する",
    "OPS01-BP06": "利益とリスクを管理しながらトレードオフを評価する",
    
    # Cost Optimization - COST03
    "COST03-BP01": "詳細な情報ソースを設定する",
    "COST03-BP02": "コストと使用状況に組織情報を追加する",
    "COST03-BP03": "コスト配分カテゴリを特定する",
    "COST03-BP04": "組織のメトリクスを確立する",
    "COST03-BP05": "請求とコスト管理ツールを設定する",
    "COST03-BP06": "ワークロードメトリクスに基づいてコストを配分する",
    
    # Reliability - REL02
    "REL02-BP01": "ワークロードのパブリックエンドポイントに高可用性ネットワーク接続を使用する",
    "REL02-BP02": "クラウドとオンプレミス環境のプライベートネットワーク間に冗長接続をプロビジョニングする",
    "REL02-BP03": "IPサブネット割り当てが拡張と可用性を考慮していることを確認する",
    "REL02-BP04": "多対多メッシュよりもハブアンドスポークトポロジを優先する",
    "REL02-BP05": "接続されているすべてのプライベートアドレス空間でプライベートIPアドレス範囲が重複しないようにする",
}

def main():
    """メイン処理"""
    print("BP タイトルマッピング:")
    print("=" * 80)
    
    for bp_id in sorted(BP_TITLES_EN.keys()):
        en_title = BP_TITLES_EN.get(bp_id, "")
        ja_title = BP_TITLES_JA.get(bp_id, "")
        print(f"{bp_id}:")
        print(f"  EN: {en_title}")
        print(f"  JA: {ja_title}")
        print()
    
    # JSONファイルとして出力
    output = {
        "english": BP_TITLES_EN,
        "japanese": BP_TITLES_JA
    }
    
    with open("bp_titles_mapping.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    print(f"マッピングファイルを生成しました: bp_titles_mapping.json")
    print(f"総BP数: {len(BP_TITLES_EN)}")

if __name__ == "__main__":
    main()

