# 全6柱対応プロンプトテンプレート

## 対応Pillar一覧

| Pillar | プレフィックス | 日本語名 | PDFファイル | セクション数 | 総BP数 |
|--------|---------------|----------|-------------|-------------|--------|
| Operational Excellence | OPS | 運用上の優秀性 | doc_ops.pdf | 10 | 62 |
| Security | SEC | セキュリティ | doc_sec.pdf | 11 | 63 |
| Reliability | REL | 信頼性 | doc_rel.pdf | 13 | 65 |
| Performance Efficiency | PERF | パフォーマンス効率性 | doc_perf.pdf | 5 | 32 |
| Cost Optimization | COST | コスト最適化 | doc_cost.pdf | 11 | 50 |
| Sustainability | SUS | 持続可能性 | doc_sus.pdf | 6 | 29 |

**総計: 301 ベストプラクティス**

## セクション別ベストプラクティス数

### Operational Excellence (OPS)
- OPS01: 6 BPs, OPS02: 6 BPs, OPS03: 7 BPs, OPS04: 5 BPs, OPS05: 10 BPs, OPS06: 4 BPs
- OPS07: 6 BPs, OPS08: 5 BPs, OPS09: 3 BPs, OPS10: 7 BPs, OPS11: 9 BPs

### Security (SEC)  
- SEC01: 8 BPs, SEC02: 6 BPs, SEC03: 9 BPs, SEC04: 4 BPs, SEC05: 4 BPs, SEC06: 5 BPs
- SEC07: 4 BPs, SEC08: 4 BPs, SEC09: 3 BPs, SEC10: 8 BPs, SEC11: 8 BPs

### Reliability (REL)
- REL01: 6 BPs, REL02: 5 BPs, REL03: 3 BPs, REL04: 4 BPs, REL05: 7 BPs, REL06: 7 BPs, REL07: 4 BPs
- REL08: 5 BPs, REL09: 4 BPs, REL10: 3 BPs, REL11: 7 BPs, REL12: 5 BPs, REL13: 5 BPs

### Performance Efficiency (PERF)
- PERF01: 7 BPs, PERF02: 6 BPs, PERF03: 5 BPs, PERF04: 7 BPs, PERF05: 7 BPs

### Cost Optimization (COST)
- COST01: 9 BPs, COST02: 6 BPs, COST03: 6 BPs, COST04: 5 BPs, COST05: 6 BPs, COST06: 4 BPs
- COST07: 5 BPs, COST08: 3 BPs, COST09: 3 BPs, COST10: 2 BPs, COST11: 1 BP

### Sustainability (SUS)
- SUS01: 1 BP, SUS02: 6 BPs, SUS03: 5 BPs, SUS04: 8 BPs, SUS05: 4 BPs, SUS06: 5 BPs

## スクリプト使用例

### 簡略形式（推奨）
```bash
# 各Pillarの例
python scripts/extract_wa_bp.py OPS 01 01
python scripts/extract_wa_bp.py SEC 01 01
python scripts/extract_wa_bp.py REL 01 01
python scripts/extract_wa_bp.py PERF 01 01
python scripts/extract_wa_bp.py COST 01 01
python scripts/extract_wa_bp.py SUS 01 01

# 一括処理例
for bp in {01..06}; do
    python scripts/extract_wa_bp.py OPS 01 $bp
done
```

## PDF抽出プロンプト（汎用）

### 基本抽出
```
doc_[pillar].pdfの[PREFIX][XX]-BP[YY]の内容のみ抜き出してマークダウン形式で出力してください。
出力先は適切なディレクトリとしてください。
日本語への翻訳は不要です。英語でそのまま出力してください。
```

### 具体例
```
doc_ops.pdfのOPS01-BP01の内容のみ抜き出してマークダウン形式で出力してください。
doc_sec.pdfのSEC01-BP01の内容のみ抜き出してマークダウン形式で出力してください。
doc_rel.pdfのREL01-BP01の内容のみ抜き出してマークダウン形式で出力してください。
```

## チェックリスト生成プロンプト（汎用）

### 基本チェックリスト生成
```
「[PREFIX][XX]-BP[YY]」のベストプラクティスを満たすために実施すべきことをリストアップしてチェックリストを作成してください。
フォーマットはmarkdownです。
チェックリストにはチェックボックスを付与してください。
PDFドキュメントの「Implementation guidance」を参照が情報源です。情報源から取得した内容から厳密にチェックリストを作成してください。ただし、「Implementation guidance」からネストされている「Customer example」や「Implementation steps」は情報源として扱わないでください。
1文に対しては1つのチェックリストである必要があります。出力したドキュメントはlenses/aws_well-architected_framework/[pillar_name]に配置してください。
日本語へ翻訳してください。
```

### Pillar別ディレクトリ名
- operational_excellence_pillar
- security_pillar
- reliability_pillar
- performance_efficiency_pillar
- cost_optimization_pillar
- sustainability_pillar

## ファイル移動プロンプト（汎用）
```
作成してくれたファイルをそのディレクトリ階層にある[PREFIX][XX]ディレクトリに移動してください。既存のチェックリストは上書きして問題ありません。
```

## 一括処理プロンプト例

### セクション全体処理
```
同様に[PREFIX][XX]-BP01から[PREFIX][XX]-BP[最終BP番号]までを実施してください。
```

### 具体例（正確なBP数に基づく）
```
同様にOPS01-BP01からOPS01-BP06までを実施してください。
同様にSEC01-BP01からSEC01-BP08までを実施してください。
同様にSEC02-BP01からSEC02-BP06までを実施してください。
同様にREL01-BP01からREL01-BP06までを実施してください。
同様にPERF01-BP01からPERF01-BP07までを実施してください。
同様にCOST01-BP01からCOST01-BP09までを実施してください。
同様にSUS02-BP01からSUS02-BP06までを実施してください。
```

### BP数確認コマンド
```
# 特定のPillarのBP数を確認
python3 scripts/count_best_practices.py SEC

# 全PillarのBP数を確認  
python3 scripts/count_best_practices.py
```

## ディレクトリ構造

```
lenses/aws_well-architected_framework/
├── operational_excellence_pillar/
│   ├── OPS01/
│   ├── OPS02/
│   └── OPS03/
├── security_pillar/
│   ├── SEC01/
│   ├── SEC02/
│   └── SEC03/
├── reliability_pillar/
│   ├── REL01/
│   ├── REL02/
│   └── REL03/
├── performance_efficiency_pillar/
│   ├── PERF01/
│   ├── PERF02/
│   └── PERF03/
├── cost_optimization_pillar/
│   ├── COST01/
│   ├── COST02/
│   └── COST03/
└── sustainability_pillar/
    ├── SUS01/
    ├── SUS02/
    └── SUS03/
```

## 次回処理時の参照指示

```
これまでのOperational Excellence Pillarの処理履歴とナレッジを参照して、同様の品質で[Pillar名]の[PREFIX][XX]セクションを処理してください。
docs/extraction_process.mdとdocs/prompt_templates_all_pillars.mdの内容に従って一貫性のある抽出・生成を行ってください。
```
