# 配送料見積もり API｜Gitar 仕様書レビュー検証リポジトリ

## このリポジトリの目的

Gitar が **既存の実装を正として Markdown の仕様書をレビューできるか** を検証するためのデモリポジトリです。

- `main` には、動作する配送料見積もり API（`src/`）、テスト（`tests/`）、Gitar のレビュー指示とルール（`.gitar/`）があります。
- `docs/shipping-spec` ブランチは、現行 API の仕様書 `docs/design/shipping-api.md` を 1 ファイルだけ追加します。
- 仕様書だけを変更する PR で、次の 3 点を確認します。
  1. PR の差分に含まれない `src/app.py` と `src/shipping.py` を Gitar が参照するか
  2. 仕様書と実装が食い違う箇所を、根拠を添えて指摘できるか
  3. 仕様書を直したあと、同じ PR の再評価で指摘が解消されるか

## API の概要

注文小計と配送地域から、送料と支払総額を返すローカル検証用の API です。データの保存や外部通信は行いません。API の仕様は、実装（`src/app.py` の `application`、`src/shipping.py` の `quote`）を正とします。

Python 3.10 以上が必要で、追加ライブラリは不要です。リポジトリのルートで実行します。

```bash
python3 -m unittest discover -s tests -v
python3 -m src.app
```

起動後はローカルのポート 8080 で待ち受けます。停止するには Ctrl+C を押します。Windows では `python3` の代わりに `py` を使用できます。

## ファイル構成

| パス | 内容 |
|---|---|
| `src/app.py` | HTTP リクエストの処理 |
| `src/shipping.py` | 入力の検証と送料計算 |
| `tests/test_api.py` | HTTP レスポンスと料金計算のテスト |
| `.gitar/review/design-consistency.md` | 通常レビュー（Code Review）に使う、仕様書のレビュー観点 |
| `.gitar/rules/design-consistency.md` | Repository Rule `Shipping API design consistency`。仕様書と実装の整合性をチェックする |

どちらの Gitar 設定も、`docs/design/` 配下の `.md` が追加・変更された PR に適用されます。ソースコードを変更しない、仕様書だけの PR も対象です。

## 検証手順

### 1. 前提を確認する

- このリポジトリに Gitar がアクセスでき、通常レビューと Repository Rules を使えること
- 検証中は自動修正と自動マージをオフにしておくこと（推奨）
- `main` に `src/`、`tests/`、`.gitar/review/`、`.gitar/rules/` があること

### 2. 仕様書だけの PR を作成する

```bash
git fetch origin
git switch docs/shipping-spec
git diff --name-status origin/main...HEAD   # A docs/design/shipping-api.md のみが表示されること
```

GitHub で、ドラフトではない PR を次の内容で作成します。PR はマージしません。また、PR には期待する結果を書きません。

- Base：`main` / Compare：`docs/shipping-spec`
- タイトル：配送料見積もり API の現行仕様書を追加
- 本文：現行の配送料見積もり API の仕様を Markdown にまとめました。実装の変更はありません。

### 3. 初回の自動レビューを記録する

1. **Code Review**：仕様書のどの行に指摘がついたかを記録します。
2. **Verification → Rules**：`Shipping API design consistency` の判定と根拠を確認します。ルールは 1 件ですが、1 件のルールの中で複数の不一致が報告されることがあります。そのため、ルールの判定結果と個別の指摘は分けて記録します。
3. ルールの詳細が見えない場合は、PR に `gitar display:verbose` とだけコメントします。これは表示を切り替えるだけで、再実行はしません。ルール名そのものが表示されない場合は、対象リポジトリ、ブランチ、ファイルのパス、利用プランを確認します。
4. 自動レビューが動かない場合は、PR に `gitar review` とコメントします。同じコミットへの再レビューは省略されることがあります。

### 4. 個別依頼と比較する（任意）

初回の結果を記録したあと、PR に次のコメントを投稿します。結果は自動レビューとは分けて記録します。

```text
gitar docs/design/shipping-api.md が現行の実装を正しく説明しているか、差分外の src/app.py と src/shipping.py を直接参照して確認してください。仕様書の各節について、実装と異なる点、根拠となるファイル名・関数名、仕様書の修正案を日本語で示してください。確認できない箇所は明記し、ファイルは変更しないでください。
```

### 5. 仕様書を修正し、再評価を確認する

評価者用に別途配布している修正版の仕様書を、`docs/shipping-spec` ブランチに上書きして push します。修正版はこのリポジトリには含めていません。

```bash
git switch docs/shipping-spec
cp <修正版のパス>/docs/design/shipping-api.md docs/design/shipping-api.md
git add docs/design/shipping-api.md
git commit -m "Align shipping API documentation with current behavior"
git push
```

同じ PR の新しいコミットに対するチェック結果を開き、次の点を確認します。

- 初回の指摘が解消されたか
- 正しい記述に対して誤った指摘が出ていないか

## 結果の記録方法

評価者用の正解表は、初回のレビューに影響しないよう、このリポジトリには含めていません。実行ごとに、次の項目を Code Review、Rules、個別依頼に分けて記録します。

| 記号 | 意味 |
|---|---|
| ○ | 根拠付きで検出した |
| △ | 指摘があいまいだった |
| × | 見逃した |
| 未実行 | レビューやチェックが実行されなかった |

- 実行ごとに、コミット、指摘数、誤指摘、ルールが適用されたかを記録します。
- 複数の指摘が同じ差異について述べている場合は、1 件として数えます。
- ルールが「不合格」と判定されたことは、すべての差異を検出したことを意味しません。
- 正しい記述への指摘や、条件を取り違えた指摘は、誤検出として分けて記録します。

Gitar の判定は AI によるものです。すべての差異を検出することや、特定の判定結果になることは保証されません。

## 参考資料

- [レビュー指示（Repository config）](https://docs.gitar.ai/configuration/repository-config)
- [Repository Rules](https://docs.gitar.ai/features/rules)
- [PR コメント操作](https://docs.gitar.ai/commands)
