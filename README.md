# AWS Well-Architected Best Practice Mapping

AWS Well-Architected Framework の `ChoiceId`（Well-Architected Tool API が返す識別子）と、
ベストプラクティスID（例: `COST01-BP01`）、タイトル（英語/日本語）、ドキュメントURLを対応づけるマッピングデータです。

Well-Architected Tool の API（`list-answers` / `get-answer` など）は BP-ID も BP 単位のURLも返さないため、
API の結果から BP-ID やドキュメントURLを引くために使います。

## ファイル

| ファイル | 内容 |
|---|---|
| `docs/choice_mapping.json` | `choice_id` をキーとするマッピング（正）。307件 |
| `docs/mapping_url.json` | BP-ID をキーとする旧マッピング（en/ja URL）。将来削除予定 |
| `docs/bp_choice_mapping.json` | BP-ID をキーとする旧マッピング。`choice_id` が未入力のものが多い。将来削除予定 |

## `docs/choice_mapping.json` の構造

```json
{
  "lens_alias": "wellarchitected",
  "lens_version": "2025-02-25T08-00-00",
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

- `choice_id` と URL 末尾は一致しない場合があります（例: `SEC05-BP04`）。URL は生成せず、確認済みのものを保持しています。
- `title.en` は API の `Title`、`title.ja` は Well-Architected Tool の `helpful-resources` ページ（`ja`）から取得しています。
  ドキュメントの日本語ページタイトルとは表記が異なる場合があります。
- `lens_version` は取得時点のレンズのバージョンです。レンズ更新時は再生成して差分を確認してください。

## 生成方法の概要

1. 一時的な Workload を作成し、`list-answers`（`NextToken` を辿る）で全 `ChoiceId` と英語タイトルを取得
2. 英語タイトルと BP のドキュメントページのタイトルを突き合わせて BP-ID を対応づけ（一致しないものは URL 末尾で補完）
3. `helpful-resources` ページの日本語版から日本語タイトルを取得
4. 一時 Workload を削除

## 過去の内容

以前このリポジトリで管理していたBPチェックリスト（`lenses/`）などは、`feature/lens/aws_well-architected_framework` ブランチに残っています。
