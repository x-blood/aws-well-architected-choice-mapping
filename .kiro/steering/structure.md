# プロジェクト構造

## ディレクトリ構成

```
├── docs/                                    # ソースPDFドキュメントとドキュメント
│   ├── doc_*.pdf                           # AWS Well-Architected柱のPDF
│   ├── extraction_process.md               # 技術的抽出プロセスドキュメント
│   ├── prompt_templates_all_pillars.md     # 全柱対応AIプロンプトテンプレート
│   └── q_developer_cli_instructions.md     # Q Developer CLIガイダンス
├── lenses/aws_well-architected_framework/   # 生成されたチェックリスト（メイン出力）
│   ├── operational_excellence_pillar/       # OPS柱（68 BP）
│   ├── security_pillar/                     # SEC柱（63 BP）
│   ├── reliability_pillar/                  # REL柱（65 BP）
│   ├── performance_efficiency_pillar/       # PERF柱（32 BP）
│   ├── cost_optimization_pillar/            # COST柱（50 BP）
│   └── sustainability_pillar/               # SUS柱（29 BP）
└── scripts/                                 # 自動化と処理スクリプト
    ├── extract_wa_bp.py                    # メイン抽出スクリプト
    ├── count_best_practices.py             # BPカウントと検証
    └── create_bp_checklists.py             # チェックリスト作成ユーティリティ
```

## 命名規則

### 柱のプレフィックス
- **OPS**: 運用上の優秀性（Operational Excellence）
- **SEC**: セキュリティ（Security）
- **REL**: 信頼性（Reliability）
- **PERF**: パフォーマンス効率性（Performance Efficiency）
- **COST**: コスト最適化（Cost Optimization）
- **SUS**: 持続可能性（Sustainability）

### ファイル命名
- **ベストプラクティスID**: `{PILLAR}{SECTION:02d}-BP{NUMBER:02d}` (例: `OPS01-BP01`)
- **チェックリストファイル**: `{BP_ID}_checklist.md` (例: `OPS01-BP01_checklist.md`)
- **ディレクトリ名**: ゼロ埋めセクション (例: `OPS01/`, `SEC02/`)

### ディレクトリ構造パターン
```
lenses/aws_well-architected_framework/{pillar_name}/{SECTION_ID}/
└── {BP_ID}_checklist.md
```

## コンテンツ構成

### チェックリストファイル形式
各チェックリストは以下の構造に従います：
```markdown
# {BP_ID} {タイトル} - チェックリスト

## {タイトル}の実装

- [ ] 実行可能な項目1
- [ ] 実行可能な項目2

## 参考資料

- [AWS Well-Architected Framework - {BP_ID}](url)
```

### セクションのグループ化
ベストプラクティスは各柱内の論理的なセクションでグループ化されます：
- 各セクションには複数の関連するベストプラクティスが含まれます
- セクション番号はゼロ埋め（01、02など）
- セクション内のBP番号もゼロ埋め

## ファイル処理ルール

### 入力ファイル
- ソースPDFは`docs/`ディレクトリに配置
- `doc_{pillar}.pdf`として命名（例：`doc_ops.pdf`）

### 出力ファイル
- 生成されたすべてのチェックリストは`lenses/aws_well-architected_framework/`に配置
- 厳密なディレクトリ階層を維持
- 日本語コンテンツにはUTF-8エンコーディングを使用

### 中間ファイル
- 抽出されたコンテンツは一時的に`prepare/`ディレクトリに配置される場合があります
- これらは作業ファイルであり、最終成果物ではありません

## 柱別ベストプラクティス数

| 柱 | セクション数 | 総BP数 |
|--------|----------|-----------|
| OPS | 11 | 68 |
| SEC | 11 | 63 |
| REL | 13 | 65 |
| PERF | 5 | 32 |
| COST | 11 | 50 |
| SUS | 6 | 29 |
| **合計** | **57** | **307** |