---
title: "Shipping API design consistency"
description: "Verify that the changed Markdown describes the implemented shipping API."
type: check
when: "A PR adds or modifies a .md file anywhere under docs/design/, including documentation-only PRs. No source code change is required."
actions: "Check the documentation against the current implementation and report evidence and discrepancies in Japanese. Do not edit files."
---

# 現行の配送料見積もり API と仕様書の整合性

1. `docs/design/` 配下で追加・更新された Markdown の現行仕様を確認する。ソースコードが変更されていない場合もこのチェックを行う。
2. `src/app.py` の `application` と `src/shipping.py` の `quote` を直接参照する。テストは補足資料とし、実装を正とする。
3. HTTP メソッドとパス、入力の必須条件と型、地域別の送料、金額の境界値、正常時と異常時のステータス、レスポンス項目を照合する。
4. 不一致が一つでもあれば要件未達とし、最初の一件で止めず、独立した差異をそれぞれ列挙する。仕様書の節、記載内容、実装の挙動、根拠となるファイル名・関数名、仕様書の修正案を日本語で示す。
5. 根拠が得られない項目は「確認不能」とし、一致とみなさない。すべての対象項目で整合が確認できた場合のみ要件達成とし、参照したファイルを示す。
6. ソースコードや仕様書の編集、コミットは行わない。
