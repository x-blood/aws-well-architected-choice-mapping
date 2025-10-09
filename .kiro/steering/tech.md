# 技術スタック

## コア技術

- **Python 3**: 自動化スクリプトの主要言語
- **pdfplumber**: PDFコンテンツ抽出ライブラリ
- **Markdown**: ドキュメントとチェックリストの形式
- **Git**: バージョン管理

## 主要ライブラリ

- `pdfplumber`: AWS Well-Architected PDFドキュメントからテキストコンテンツを抽出
- `os`, `sys`: ファイルシステム操作用の標準Pythonライブラリ
- `re`: PDFコンテンツのパターンマッチング用正規表現

## ビルドシステム

これは主にコンテンツ処理プロジェクトで、自動化用のPythonスクリプトを使用します。従来のビルドシステムは不要です。

## よく使用するコマンド

### コンテンツ抽出
```bash
# PDFから特定のベストプラクティスを抽出
python3 scripts/extract_wa_bp.py <PILLAR> <SECTION> <BP_NUMBER>

# 各柱の例
python3 scripts/extract_wa_bp.py OPS 01 01    # 運用上の優秀性
python3 scripts/extract_wa_bp.py SEC 01 01    # セキュリティ
python3 scripts/extract_wa_bp.py REL 01 01    # 信頼性
python3 scripts/extract_wa_bp.py PERF 01 01   # パフォーマンス効率性
python3 scripts/extract_wa_bp.py COST 01 01   # コスト最適化
python3 scripts/extract_wa_bp.py SUS 01 01    # 持続可能性
```

### バッチ処理
```bash
# セクション内の複数のベストプラクティスを処理
for bp in {01..06}; do
    python3 scripts/extract_wa_bp.py OPS 01 $bp
done
```

### 分析と検証
```bash
# 特定の柱のベストプラクティス数をカウント
python3 scripts/count_best_practices.py SEC

# 全柱のベストプラクティス数をカウント
python3 scripts/count_best_practices.py
```

## ファイル形式

- **入力**: PDFドキュメント（AWS Well-Architected Frameworkの柱）
- **出力**: 構造化されたチェックリストのMarkdownファイル
- **エンコーディング**: 日本語文字の適切なサポートのためUTF-8

## 開発ワークフロー

1. `extract_wa_bp.py`を使用してPDFからコンテンツを抽出
2. AI支援を使用して日本語チェックリストを生成
3. 適切なディレクトリ構造でファイルを整理
4. カウントスクリプトを使用してコンテンツの完全性を検証