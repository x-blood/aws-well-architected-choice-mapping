# AWS Well-Architected Best Practice Mapping

AWS Well-Architected Framework の `ChoiceId`（Well-Architected Tool API が返す識別子）と、
ベストプラクティスID（例: `COST01-BP01`）、タイトル（英語/日本語）、ドキュメントURLを対応づけるマッピングデータです。

Well-Architected Tool の API（`list-answers` / `get-answer` など）は BP-ID も BP 単位のURLも返さないため、
API の結果から BP-ID やドキュメントURLを引くために使います。

## ファイル

| ファイル | 内容 |
|---|---|
| `docs/choice_mapping.json` | `choice_id` をキーとするマッピング。307件 |

旧マッピング（`mapping_url.json`、`bp_choice_mapping.json`）は、内容が `choice_mapping.json` に含まれるため削除しました。
必要な場合は git の履歴から参照できます。

## `docs/choice_mapping.json` の構造

```json
{
  "lens_alias": "wellarchitected",
  "lens_version": "2025-02-25T08-00-00",
  "questions": {
    "priorities": {
      "pillar_id": "operationalExcellence",
      "title": { "en": "How do you determine what your priorities are?", "ja": "優先順位はどのように決定すればよいでしょうか?" }
    }
  },
  "choices": {
    "ops_priorities_ext_cust_needs": {
      "bp_id": "OPS01-BP01",
      "pillar_id": "operationalExcellence",
      "question_id": "priorities",
      "title": { "en": "Evaluate external customer needs", "ja": "外部顧客のニーズを評価する" },
      "url": {
        "en": "https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_priorities_ext_cust_needs.html",
        "ja": "https://docs.aws.amazon.com/ja_jp/wellarchitected/latest/operational-excellence-pillar/ops_priorities_ext_cust_needs.html"
      }
    }
  }
}
```

- `questions` は質問（Well-Architected Tool の Question）単位の情報です。`choices` の `question_id` から参照します。57件。
- `questions.*.title.en` は API の `QuestionTitle` です。`title.ja` は API から取得できないため、Well-Architected Tool（マネジメントコンソール）の表示を手作業でコピーしています。全角・半角の記号（`?` と `？` など）はコンソールの表記のままで、統一していません。
- `choice_id` と URL 末尾は一致しない場合があります（例: `SEC05-BP04`）。URL は生成せず、確認済みのものを保持しています。
- `title.en` は API の `Title`、`title.ja` は Well-Architected Tool の `helpful-resources` ページ（`ja`）から取得しています。
  ドキュメントの日本語ページタイトルとは表記が異なる場合があります。
- `lens_version` は取得時点のレンズのバージョンです。レンズ更新時は再生成して差分を確認してください。

## 生成方法の概要

1. 一時的な Workload を作成し、`list-answers`（`NextToken` を辿る）で全 `ChoiceId` と英語タイトルを取得
2. 英語タイトルと BP のドキュメントページのタイトルを突き合わせて BP-ID を対応づけ（一致しないものは URL 末尾で補完）
3. `helpful-resources` ページの日本語版から日本語タイトルを取得
4. 一時 Workload を削除

## ライセンス

[MIT License](LICENSE) です。
ただし、ベストプラクティスのタイトルやドキュメントURLなど、AWS が作成したコンテンツの権利は AWS に帰属します。

## 過去の内容

以前このリポジトリで管理していたBPチェックリスト（`lenses/`）などは、`feature/lens/aws_well-architected_framework` ブランチに残っています。
