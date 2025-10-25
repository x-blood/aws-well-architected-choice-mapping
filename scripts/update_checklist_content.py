#!/usr/bin/env python3
"""
AWS Well-Architected Framework チェックリストの内容を公式ドキュメントに基づいて更新するスクリプト
簡潔さを維持しながら（4-8項目、10-15行程度）、公式ドキュメントの要点を抽出
"""

import json
import os
import re
from pathlib import Path

def create_concise_checklist(bp_id, title, content_data):
    """公式ドキュメントの内容から簡潔なチェックリストを生成"""
    
    # BP IDに基づいて適切なチェックリスト項目を生成
    if bp_id == "COST01-BP03":
        return f"""# {title} - チェックリスト

## 予算と予測の確立

- [ ] クラウドの変動性に対応した動的な予算プロセスを確立する
- [ ] ビジネスドライバーに基づく予測アルゴリズムを実装する
- [ ] AWS Cost Explorerを使用してトレンドベースの予測を設定する
- [ ] AWS Budgetsでカスタム予算を設定し、アラートを構成する

## 継続的な監視

- [ ] 予算と予測のパフォーマンスを定期的にレビューする
- [ ] 予測と実際のコストの差異を分析し、プロセスを改善する"""

    elif bp_id == "COST01-BP04":
        return f"""# {title} - チェックリスト

## コスト意識の実装

- [ ] 変更管理プロセスにコスト測定を組み込む
- [ ] インシデント管理プロセスでコスト異常を調査する
- [ ] 自動化やツールによるコスト削減のROIを評価する
- [ ] コスト配分（showback/chargeback）を実装する

## 組織的な取り組み

- [ ] 従業員トレーニングプログラムにコスト意識を組み込む
- [ ] AWS Cost Anomaly Detection、AWS Budgetsなどの無料ツールを活用する
- [ ] 自己持続的なコスト意識文化を確立する"""

    elif bp_id == "COST01-BP05":
        return f"""# {title} - チェックリスト

## レポートとアラートの設定

- [ ] AWS Cost Explorerでコストと使用状況を可視化する
- [ ] AWS Budgets Reportsで予算の進捗を追跡する
- [ ] AWS Budgetsでカスタム予算を設定し、アラートを構成する
- [ ] AWS Cost Anomaly Detectionで異常な支出を検出する

## 定期的な分析

- [ ] コスト最適化のための専用セッションを実施する
- [ ] AWS Trusted Advisorでコスト最適化の推奨事項を確認する
- [ ] Savings Plans、Reserved Instancesの推奨事項をレビューする
- [ ] コスト削減機会を特定し、実装する"""

    elif bp_id == "COST01-BP06":
        return f"""# {title} - チェックリスト

## プロアクティブな監視

- [ ] AWS Cost Explorerで日次または頻繁なコスト分析ルーチンを確立する
- [ ] 可視化ダッシュボードをオフィス全体に設置する
- [ ] AWS Budgetsで日次粒度の予算を設定する
- [ ] AWS Cost Anomaly Detectionでコスト監視を設定する

## 継続的な改善

- [ ] コスト最適化の定期的なサイクルを設定する
- [ ] 負のトレンドを特定し修正する
- [ ] 正のトレンドを組織全体に普及させる
- [ ] Cost Intelligence Dashboardで高度な分析を実施する"""

    elif bp_id == "COST01-BP07":
        return f"""# {title} - チェックリスト

## 情報収集の自動化

- [ ] AWS News BlogとWhat's New Blogを購読する
- [ ] AWS Cost Managementブログを定期確認する
- [ ] AWS価格削減の履歴を追跡する
- [ ] アカウントチームとの定期的なミーティングを設定する

## 継続的な学習

- [ ] ローカルのAWSサミットやミートアップに参加する
- [ ] 仮想イベントでAWSエキスパートの話を聞く
- [ ] 新しいサービスと機能のリリースを追跡する
- [ ] 業界トレンドとAWSサービスについて議論する"""

    elif bp_id == "COST01-BP08":
        return f"""# {title} - チェックリスト

## コスト意識文化の構築

- [ ] エンジニアリングチームにコスト可視性を提供する
- [ ] コストと使用状況をゲーミフィケーションする
- [ ] コスト効率の成果を認識・報酬する
- [ ] ワークロードの事前定義予算要件を作成する

## 組織的な取り組み

- [ ] 技術チームにクラウドコストを報告する
- [ ] 変更のコスト影響を議論するアジェンダ項目を作成する
- [ ] 成功事例を共有し、ポジティブな態度を醸成する
- [ ] 技術チームにAWSクラウドのリソースコスト意識を教育する"""

    elif bp_id == "COST01-BP09":
        return f"""# {title} - チェックリスト

## ビジネス価値の定量化

- [ ] コスト最適化の投資対効果をステークホルダーに説明する
- [ ] コスト削減以外の効率改善を測定する
- [ ] 新しい収益機会を特定し定量化する
- [ ] 組織のアジリティ向上を測定する

## 継続的な改善

- [ ] リソースライフサイクル管理の効果を測定する
- [ ] 自動化によるスタッフ生産性向上を定量化する
- [ ] 将来のAWSコストを予測し、財務予測性を向上させる
- [ ] コスト最適化活動の成果を定期的にレビューする"""

    else:
        # デフォルトのテンプレート
        return f"""# {title} - チェックリスト

## 実装項目

- [ ] 公式ドキュメントに基づく実装項目1
- [ ] 公式ドキュメントに基づく実装項目2
- [ ] 公式ドキュメントに基づく実装項目3
- [ ] 公式ドキュメントに基づく実装項目4"""

def update_checklist_file(file_path, new_content):
    """チェックリストファイルを更新"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"✅ 更新完了: {file_path}")
        return True
    except Exception as e:
        print(f"❌ 更新失敗: {file_path} - {e}")
        return False

def main():
    """メイン処理"""
    base_dir = Path("/home/xblood/tech/my/aws-well-architected-best-practices-checklist")
    
    # COST01のBP情報
    cost01_bps = {
        "COST01-BP03": "クラウド予算と予測を確立する",
        "COST01-BP04": "組織プロセスにコスト意識を実装する", 
        "COST01-BP05": "コスト最適化についてレポートと通知を行う",
        "COST01-BP06": "コストをプロアクティブに監視する",
        "COST01-BP07": "新しいサービスリリースに最新の状態を保つ",
        "COST01-BP08": "コスト意識文化を作成する",
        "COST01-BP09": "コスト最適化からビジネス価値を定量化する"
    }
    
    updated_count = 0
    
    for bp_id, title in cost01_bps.items():
        file_path = base_dir / f"lenses/aws_well-architected_framework/cost_optimization_pillar/COST01/{bp_id}_checklist.md"
        
        if file_path.exists():
            # 簡潔なチェックリストを生成
            new_content = create_concise_checklist(bp_id, title, None)
            
            # ファイルを更新
            if update_checklist_file(file_path, new_content):
                updated_count += 1
        else:
            print(f"⚠️  ファイルが見つかりません: {file_path}")
    
    print(f"\n🎉 更新完了: {updated_count}個のファイルを更新しました")

if __name__ == "__main__":
    main()
