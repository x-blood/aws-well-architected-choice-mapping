# Q Developer CLI 指示ガイド

Q Developer CLIで効率的にWell-Architected Framework のベストプラクティス処理を行うための指示例集です。

## 基本的な処理フロー

### 1. PDF抽出からチェックリスト作成まで（一連の流れ）

```
これまでのOperational Excellence Pillarの処理履歴とナレッジを参照して、同様の品質でSecurity PillarのSEC01セクションを処理してください。

手順：
1. python3 scripts/extract_wa_bp.py SEC 01 01 を実行してPDFから抽出
2. 「SEC01-BP01」のベストプラクティスを満たすために実施すべきことをリストアップしてチェックリストを作成
3. prepareにあるドキュメントSEC01-BP01.mdの「Implementation guidance」を参照が情報源
4. 1文に対しては1つのチェックリストとし、日本語へ翻訳
5. 作成したファイルをlenses/aws_well-architected_framework/security_pillar/SEC01/ディレクトリに配置

docs/extraction_process.mdとdocs/prompt_templates_all_pillars.mdの内容に従って一貫性のある抽出・生成を行ってください。
```

### 2. 一括処理指示

```
SEC01-BP01からSEC01-BP06まで同じ流れで処理してください。各ベストプラクティスについて：
1. スクリプト実行でPDF抽出
2. Implementation guidanceからチェックリスト作成
3. 日本語翻訳
4. 適切なディレクトリに配置

これまでのOPS処理と同じ品質基準を維持してください。
```

### 3. 他のPillar処理指示

```
同様にReliability PillarのREL01セクション（REL01-BP01からREL01-BP06まで）を処理してください。
スクリプトは python3 scripts/extract_wa_bp.py REL 01 01 の形式で実行し、
lenses/aws_well-architected_framework/reliability_pillar/REL01/ に配置してください。
```

## 効率的な指示のポイント

### 短縮指示（慣れてきた場合）
```
SEC02セクション全体を処理してください。OPS処理と同じ手順で。
```

### 品質確認指示
```
作成したチェックリストが以下の基準を満たしているか確認してください：
- 各項目が実行可能なアクション
- 1文1項目の原則
- 日本語翻訳が自然
- 技術用語が適切に保持
- チェックボックス形式
```

### トラブルシューティング指示
```
スクリプト実行でエラーが出た場合は、PDFファイルの存在確認とパス修正を行ってください。
また、抽出できない場合は手動でPDF内容を確認し、該当セクションを特定してください。
```

## 推奨する指示の流れ

1. **初回**: 詳細な手順を含む完全な指示
2. **2回目以降**: 「同様に[PILLAR][SECTION]を処理」の短縮指示
3. **品質確認**: 定期的に品質基準の確認指示
4. **一括処理**: セクション全体やPillar全体の処理指示

## Pillar別指示テンプレート

### Security Pillar
```
Security PillarのSEC[XX]セクションを処理してください。
python3 scripts/extract_wa_bp.py SEC [XX] [YY] でPDF抽出し、
lenses/aws_well-architected_framework/security_pillar/SEC[XX]/ に配置。
```

### Reliability Pillar
```
Reliability PillarのREL[XX]セクションを処理してください。
python3 scripts/extract_wa_bp.py REL [XX] [YY] でPDF抽出し、
lenses/aws_well-architected_framework/reliability_pillar/REL[XX]/ に配置。
```

### Performance Efficiency Pillar
```
Performance Efficiency PillarのPERF[XX]セクションを処理してください。
python3 scripts/extract_wa_bp.py PERF [XX] [YY] でPDF抽出し、
lenses/aws_well-architected_framework/performance_efficiency_pillar/PERF[XX]/ に配置。
```

### Cost Optimization Pillar
```
Cost Optimization PillarのCOST[XX]セクションを処理してください。
python3 scripts/extract_wa_bp.py COST [XX] [YY] でPDF抽出し、
lenses/aws_well-architected_framework/cost_optimization_pillar/COST[XX]/ に配置。
```

### Sustainability Pillar
```
Sustainability PillarのSUS[XX]セクションを処理してください。
python3 scripts/extract_wa_bp.py SUS [XX] [YY] でPDF抽出し、
lenses/aws_well-architected_framework/sustainability_pillar/SUS[XX]/ に配置。
```

## 変数置換ガイド

- `[XX]`: セクション番号（01, 02, 03, ...）
- `[YY]`: ベストプラクティス番号（01, 02, 03, ...）
- `[PILLAR]`: Pillar名（Security, Reliability, etc.）
- `[SECTION]`: セクション識別子（SEC01, REL01, etc.）

これにより、効率的かつ一貫性のある品質でWell-Architected Frameworkの全ベストプラクティスを処理できます。
