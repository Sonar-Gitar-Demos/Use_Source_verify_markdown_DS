# 配送料見積もり API

注文小計と配送地域から、送料と支払総額を返すローカル検証用の API です。データの保存や外部通信は行いません。

Python 3.10 以上。追加ライブラリは不要です。リポジトリのルートで実行します。

```bash
python3 -m unittest discover -s tests -v
python3 -m src.app
```

起動後はローカルのポート 8080 で待ち受けます。停止するには Ctrl+C を押します。Windows では `python3` の代わりに `py` を使用できます。

- `src/app.py`：HTTP リクエストの処理
- `src/shipping.py`：入力の検証と送料計算
- `tests/test_api.py`：HTTP レスポンスと料金計算のテスト
- `.gitar/review/`：設計書のレビュー観点
- `.gitar/rules/`：設計書と実装の整合性チェック
