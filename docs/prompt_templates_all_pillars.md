# プロンプトテンプレート

## BP数
BP数は`mapping_url.json`で管理されており、以下の通りです：
- 総計: 307 ベストプラクティス
- 各セクション別の詳細は上記表を参照

## チェックリスト生成プロンプトの例

```
「[PREFIX][XX]-BP[YY]」のベストプラクティスを満たすために実施すべきことをリストアップしてチェックリストを作成してください。
フォーマットはmarkdownです。
チェックリストにはチェックボックスを付与してください。
「Implementation guidance」を参照が情報源です。情報源から取得した内容から厳密にチェックリストを作成してください。ただし、「Implementation guidance」からネストされている「Customer example」や「Implementation steps」は情報源として扱わないでください。
1文に対しては1つのチェックリストである必要があります。出力したドキュメントはlenses/aws_well-architected_framework/[pillar_name]に配置してください。
日本語へ翻訳してください。
```
