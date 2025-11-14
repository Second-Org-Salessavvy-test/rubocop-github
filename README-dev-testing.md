# 開発テストガイド

このドキュメントはローカル開発のセットアップと基本的なテスト手法を説明します。

## 前提条件
- Python 3.10以上
- pip（パッケージマネージャ）

## セットアップ
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt  # ある場合
```

## ローカル実行
```bash
python add_two_numbers.py --a 2 --b 3
```

## 簡易チェック
- Lint: `ruff .` または `flake8 .`（設定されている場合）
- フォーマット: `black .`（設定されている場合）

## 基本的なテスト戦略
- 純粋関数の単体テスト（例: `add(a, b)`）
- 入力検証: 非数値を拒否する
- CLIの挙動: 正しい終了コードとメッセージを確認する

## 環境に関する注意
- ローカルの上書きには `.env` を使用（秘密情報はコミットしない）
- 再現性のため、構成は YAML/JSON の使用を推奨
