# AWS Well-Architected Best Practices Checklist

AWS Well-Architected Frameworkの6つの柱に基づいたベストプラクティスチェックリスト集です。

## プロジェクト構成

```
├── docs/                                    # 元となるPDFドキュメント
│   ├── doc_ops.pdf                         # Operational Excellence
│   ├── doc_sec.pdf                         # Security
│   ├── doc_rel.pdf                         # Reliability
│   ├── doc_perf.pdf                        # Performance Efficiency
│   ├── doc_cost.pdf                        # Cost Optimization
│   └── doc_sus.pdf                         # Sustainability
├── lenses/aws_well-architected_framework/   # チェックリスト
│   ├── operational_excellence_pillar/
│   │   ├── OPS01/                          # 組織の優先事項
│   │   ├── OPS02/                          # 関係性と所有権  
│   │   └── OPS03/                          # 組織文化
│   ├── security_pillar/
│   │   ├── SEC01/                          # セキュリティ基盤
│   │   ├── SEC02/                          # アイデンティティとアクセス管理
│   │   └── SEC03-SEC11/                    # その他のセキュリティ領域
│   ├── reliability_pillar/
│   ├── performance_efficiency_pillar/
│   ├── cost_optimization_pillar/
│   └── sustainability_pillar/
├── scripts/                                # 抽出・作成スクリプト
└── docs/extraction_process.md              # 抽出プロセスドキュメント
```

## 処理済みセクション

#### Operational Excellence Pillar (68 BPs / 11 sections)
- ✅ **OPS01 (組織の優先事項)**: BP01-BP06 完了（6/6）
- ✅ **OPS02 (関係性と所有権)**: BP01-BP06 完了（6/6）
- ✅ **OPS03 (組織文化)**: BP01-BP07 完了（7/7）
- ✅ **OPS04 (設計原則)**: BP01-BP05 完了（5/5）
- ✅ **OPS05 (設計標準)**: BP01-BP10 完了（10/10）
- ✅ **OPS06 (運用準備)**: BP01-BP04 完了（4/4）
- ✅ **OPS07 (運用準備レビュー)**: BP01-BP06 完了（6/6）
- ✅ **OPS08 (運用の理解)**: BP01-BP05 完了（5/5）
- ✅ **OPS09 (イベント対応)**: BP01-BP03 完了（3/3）
- ✅ **OPS10 (学習と改善)**: BP01-BP07 完了（7/7）
- ✅ **OPS11 (継続的改善)**: BP01-BP09 完了（9/9）

**Operational Excellence Pillar完了: 68/68 BPs（100%）**

#### Security Pillar (63 BPs / 11 sections)
- ✅ **SEC01 (セキュリティ基盤)**: BP01-BP08 完了（8/8）
- ✅ **SEC02 (アイデンティティ管理)**: BP01-BP06 完了（6/6）
- ✅ **SEC03 (権限管理)**: BP01-BP09 完了（9/9）
- ✅ **SEC04 (検知制御)**: BP01-BP04 完了（4/4）
- ✅ **SEC05 (インフラストラクチャ保護)**: BP01-BP04 完了（4/4）
- ✅ **SEC06 (データ分類)**: BP01-BP05 完了（5/5）
- ✅ **SEC07 (保存時のデータ保護)**: BP01-BP04 完了（4/4）
- ✅ **SEC08 (転送時のデータ保護)**: BP01-BP04 完了（4/4）
- ✅ **SEC09 (インシデント対応)**: BP01-BP03 完了（3/3）
- ✅ **SEC10 (アプリケーションセキュリティ)**: BP01-BP08 完了（8/8）
- ✅ **SEC11 (セキュリティの継続的改善)**: BP01-BP08 完了（8/8）

**Security Pillar完了: 63/63 BPs（100%）**

#### Reliability Pillar (65 BPs / 13 sections)
- ✅ **REL01 (基盤の管理)**: BP01-BP06 完了（6/6）
- ✅ **REL02 (ワークロードアーキテクチャ)**: BP01-BP05 完了（5/5）
- ✅ **REL03 (変更管理)**: BP01-BP03 完了（3/3）
- ✅ **REL04 (障害管理)**: BP01-BP04 完了（4/4）
- ✅ **REL05 (需要管理)**: BP01-BP07 完了（7/7）
- ✅ **REL06 (データ管理)**: BP01-BP07 完了（7/7）
- ✅ **REL07 (監視)**: BP01-BP04 完了（4/4）
- ✅ **REL08 (変更の実装)**: BP01-BP05 完了（5/5）
- ✅ **REL09 (バックアップ管理)**: BP01-BP04 完了（4/4）
- ✅ **REL10 (分離と冗長性)**: BP01-BP03 完了（3/3）
- ✅ **REL11 (運用準備)**: BP01-BP07 完了（7/7）
- ✅ **REL12 (進化)**: BP01-BP05 完了（5/5）
- ✅ **REL13 (災害復旧)**: BP01-BP05 完了（5/5）

**Reliability Pillar完了: 65/65 BPs（100%）**

#### Performance Efficiency Pillar (32 BPs / 5 sections)
- ✅ **PERF01 (アーキテクチャ選択)**: BP01-BP07 完了（7/7）
- ✅ **PERF02 (コンピューティング)**: BP01-BP06 完了（6/6）
- ✅ **PERF03 (ストレージ)**: BP01-BP05 完了（5/5）
- ✅ **PERF04 (データベース)**: BP01-BP07 完了（7/7）
- ✅ **PERF05 (ネットワーク)**: BP01-BP07 完了（7/7）

**Performance Efficiency Pillar完了: 32/32 BPs（100%）**

#### Cost Optimization Pillar (50 BPs / 11 sections)
- ✅ **COST01 (クラウド財務管理)**: BP01-BP09 完了（9/9）
- ✅ **COST02 (支出とコスト認識)**: BP01-BP06 完了（6/6）
- ✅ **COST03 (コスト効率の高いリソース)**: BP01-BP06 完了（6/6）
- ✅ **COST04 (マネージドサービス活用)**: BP01-BP05 完了（5/5）
- ✅ **COST05 (データ転送とストレージ)**: BP01-BP06 完了（6/6）
- ✅ **COST06 (需要と供給の管理)**: BP01-BP04 完了（4/4）
- ✅ **COST07 (料金モデル最適化)**: BP01-BP05 完了（5/5）
- ✅ **COST08 (コスト最適化管理)**: BP01-BP03 完了（3/3）
- ✅ **COST09 (新サービス評価)**: BP01-BP03 完了（3/3）
- ✅ **COST10 (コスト最適化進化)**: BP01-BP02 完了（2/2）
- ✅ **COST11 (持続可能性)**: BP01 完了（1/1）

**Cost Optimization Pillar完了: 50/50 BPs（100%）**

#### Sustainability Pillar (29 BPs / 6 sections)
- ✅ **SUS01 (持続可能性の目標)**: BP01 完了（1/1）
- ✅ **SUS02 (持続可能性の改善)**: BP01-BP06 完了（6/6）
- ✅ **SUS03 (測定と最適化)**: BP01-BP05 完了（5/5）
- ✅ **SUS04 (利用率とパフォーマンス)**: BP01-BP08 完了（8/8）
- ✅ **SUS05 (開発とデプロイメント)**: BP01-BP04 完了（4/4）
- ✅ **SUS06 (継続的改善)**: BP01-BP05 完了（5/5）

**Sustainability Pillar完了: 29/29 BPs（100%）**

**総計: 307 ベストプラクティス**

## 自動化スクリプト

PDFからのベストプラクティス抽出には汎用スクリプトを使用（0埋め対応済み）：

```bash
# 基本形式（0埋めで統一）
python3 scripts/extract_wa_bp.py OPS 01 01    # Operational Excellence
python3 scripts/extract_wa_bp.py SEC 01 01    # Security
python3 scripts/extract_wa_bp.py REL 01 01    # Reliability
python3 scripts/extract_wa_bp.py PERF 01 01   # Performance Efficiency
python3 scripts/extract_wa_bp.py COST 01 01   # Cost Optimization
python3 scripts/extract_wa_bp.py SUS 01 01    # Sustainability

# ベストプラクティス数の確認
python3 scripts/count_best_practices.py SEC   # 特定のPillar
python3 scripts/count_best_practices.py       # 全Pillar

# 複数のベストプラクティスを一括処理（0埋め形式）
for bp in {01..06}; do
    python3 scripts/extract_wa_bp.py OPS 01 $bp
done
```

## 使用方法

1. 該当するセクションのディレクトリを参照
2. 実装したいベストプラクティスのチェックリストを選択
3. 各項目を順次実行し、完了時にチェックボックスをマーク
4. 組織の状況に応じて項目をカスタマイズ

## 技術詳細

詳細な抽出プロセスと技術仕様については以下を参照してください：
- [docs/extraction_process.md](docs/extraction_process.md) - 抽出プロセスと技術仕様
- [docs/prompt_templates_all_pillars.md](docs/prompt_templates_all_pillars.md) - 全Pillar対応プロンプト
- [docs/q_developer_cli_instructions.md](docs/q_developer_cli_instructions.md) - Q Developer CLI指示ガイド

## 生成AI活用履歴

このプロジェクトでは、以下のプロンプトパターンを使用してベストプラクティスの抽出とチェックリスト生成を行いました：

### 基本抽出プロンプト（汎用）
```
doc_[pillar].pdfの[PREFIX][XX]-BP[YY]の内容のみ抜き出してマークダウン形式で出力してください。
日本語への翻訳は不要です。英語でそのまま出力してください。
```

### チェックリスト生成プロンプト（汎用）
```
「[PREFIX][XX]-BP[YY]」のベストプラクティスを満たすために実施すべきことをリストアップしてチェックリストを作成してください。
「Implementation guidance」を参照が情報源です。
1文に対しては1つのチェックリストである必要があります。
日本語へ翻訳してください。
```

次回の処理時は、以下のドキュメントを参照して一貫性のある抽出・生成を行ってください：
- `docs/extraction_process.md` - 技術的な抽出プロセス
- `docs/prompt_templates_all_pillars.md` - 全Pillar対応プロンプト集
- `docs/q_developer_cli_instructions.md` - Q Developer CLI指示ガイド

## 今後の拡張

- OPS04-OPS11セクションの処理
- SEC01の残り2BP（BP07-BP08）の詳細処理
- REL01-REL13セクションの処理
- PERF01-PERF05セクションの処理
- COST01-COST11セクションの処理
- SUS01-SUS06セクションの処理
- 自動翻訳機能の統合
- チェックリスト進捗管理機能
