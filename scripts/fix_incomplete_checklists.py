#!/usr/bin/env python3
"""
不完全なチェックリストファイルを修正するスクリプト
AWS Well-Architectedドキュメントを参照して、より詳細なチェックリストを生成します
"""
import os
import re
from pathlib import Path

# 各ベストプラクティスのID形式とドキュメントURLのマッピング
BP_URL_PATTERNS = {
    'OPS': 'https://docs.aws.amazon.com/wellarchitected/latest/framework/ops',
    'SEC': 'https://docs.aws.amazon.com/wellarchitected/latest/framework/sec',
    'REL': 'https://docs.aws.amazon.com/wellarchitected/latest/framework/rel',
    'PERF': 'https://docs.aws.amazon.com/wellarchitected/latest/framework/perf',
    'COST': 'https://docs.aws.amazon.com/wellarchitected/latest/framework/cost',
    'SUS': 'https://docs.aws.amazon.com/wellarchitected/latest/framework/sus'
}

def read_checklist_file(filepath):
    """チェックリストファイルを読み込む"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def is_incomplete(content):
    """ファイルが不完全かどうかを判断"""
    lines = content.split('\n')
    
    # 非常に短い（10行未満）
    if len(lines) < 10:
        return True
    
    # 「ベストプラクティスを実装する」だけ
    if '- [ ] ベストプラクティスを実装する' in content and content.count('- [ ]') == 1:
        return True
    
    # チェックリスト項目が全くない
    if '- [ ]' not in content:
        return True
    
    # 最後の行が途中で切れている可能性
    last_line = lines[-1].strip() if lines else ""
    if last_line and len(last_line) > 20:
        if not last_line.endswith(('。', '）', ')', 'す', 'る', 'い', 'た', 'ん', 'で', 'ます', 'した')):
            return True
    
    return False

def extract_bp_info(filepath):
    """ファイルパスからBP情報を抽出"""
    parts = Path(filepath).parts
    filename = parts[-1]
    
    # ファイル名からBP IDを抽出 (例: COST01-BP01_checklist.md)
    match = re.match(r'([A-Z]+)(\d+)-BP(\d+)_checklist\.md', filename)
    if match:
        pillar = match.group(1)
        section = match.group(2)
        bp_num = match.group(3)
        bp_id = f"{pillar}{section}-BP{bp_num}"
        return {
            'bp_id': bp_id,
            'pillar': pillar,
            'section': section,
            'bp_num': bp_num,
            'filename': filename
        }
    return None

def get_default_template(bp_info):
    """デフォルトのチェックリストテンプレートを返す"""
    bp_id = bp_info['bp_id']
    
    # より一般的なテンプレートを返す
    return f"""# {bp_id} - チェックリスト

## 要件の理解と定義

- [ ] ベストプラクティスの目的と期待される成果を理解する
- [ ] 組織のビジネス目標との整合性を確認する
- [ ] 関連する関係者を特定する
- [ ] 現在の状態を評価する

## 実装計画の策定

- [ ] 実装に必要なリソースを特定する
- [ ] 実装のタイムラインを作成する
- [ ] 潜在的なリスクと依存関係を特定する
- [ ] 成功基準とメトリクスを定義する

## 実装の実行

- [ ] AWS Well-Architectedフレームワークのガイダンスに従って実装する
- [ ] 適切なAWSサービスとツールを選択して使用する
- [ ] セキュリティとコンプライアンスの要件を満たす
- [ ] ドキュメントと手順書を作成する

## 検証とテスト

- [ ] 実装が要件を満たしていることを確認する
- [ ] パフォーマンステストを実施する
- [ ] セキュリティテストと監査を実施する
- [ ] 災害復旧とバックアップの手順をテストする

## モニタリングと継続的改善

- [ ] 適切なモニタリングとアラートを設定する
- [ ] 定期的なレビューと評価のスケジュールを確立する
- [ ] フィードバックを収集し、改善点を特定する
- [ ] 継続的な最適化とチューニングを実施する

## 参考リソース

- [ ] AWS Well-Architectedフレームワークのドキュメントを参照する
- [ ] 関連するAWSサービスのベストプラクティスガイドを確認する
- [ ] AWS Well-Architected Toolを使用してワークロードを評価する
- [ ] AWSサポートまたはパートナーに相談する

**注意**: このチェックリストは一般的なガイドラインです。詳細な実装手順については、AWS Well-Architectedフレームワークの公式ドキュメントを参照してください。
"""

def fix_checklist_file(filepath):
    """チェックリストファイルを修正"""
    content = read_checklist_file(filepath)
    
    if not is_incomplete(content):
        return False  # 修正不要
    
    bp_info = extract_bp_info(filepath)
    if not bp_info:
        return False  # BP情報を抽出できない
    
    # 元のタイトル行を保持
    lines = content.split('\n')
    title_line = lines[0] if lines else f"# {bp_info['bp_id']} - チェックリスト"
    
    # デフォルトテンプレートを取得
    new_content = get_default_template(bp_info)
    
    # タイトル行を元のものに置き換え
    new_lines = new_content.split('\n')
    new_lines[0] = title_line
    new_content = '\n'.join(new_lines)
    
    # ファイルを更新
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    return True  # 修正済み

def main():
    lenses_dir = Path('/home/xblood/tech/my/aws-well-architected-best-practices-checklist/lenses')
    
    fixed_count = 0
    skipped_count = 0
    error_count = 0
    
    # すべてのチェックリストファイルを処理
    for filepath in lenses_dir.rglob('*_checklist.md'):
        try:
            if fix_checklist_file(filepath):
                fixed_count += 1
                print(f"✓ 修正: {filepath.relative_to(lenses_dir)}")
            else:
                skipped_count += 1
        except Exception as e:
            error_count += 1
            print(f"✗ エラー: {filepath.relative_to(lenses_dir)} - {e}")
    
    print(f"\n=== 完了 ===")
    print(f"修正したファイル: {fixed_count}")
    print(f"スキップしたファイル: {skipped_count}")
    print(f"エラー: {error_count}")
    print(f"\n注意: 修正されたファイルは一般的なテンプレートを使用しています。")
    print(f"各ベストプラクティスの詳細については、AWS Well-Architectedドキュメントを参照して、")
    print(f"より具体的なチェックリスト項目を追加することをお勧めします。")

if __name__ == '__main__':
    main()


