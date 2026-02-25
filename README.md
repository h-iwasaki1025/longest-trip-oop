# 最長片道きっぷの旅 — OOP版

株式会社ドリーム・アーツ 2027年新卒エンジニア採用コーディングテストの解答。

## プロジェクト構成

```
longest_trip_oop/
├── main.py     # エントリーポイント
├── graph.py    # RailwayGraph クラス（グラフ管理）
├── parser.py   # InputParser クラス（入力解析）
└── solver.py   # LongestPathSolver クラス（探索ロジック）
```

## クラス設計

| クラス              | ファイル    | 責務                                    |
| ------------------- | ----------- | --------------------------------------- |
| `RailwayGraph`      | `graph.py`  | 無向重み付きグラフのデータ管理          |
| `InputParser`       | `parser.py` | 標準入力の解析とグラフ構築              |
| `LongestPathSolver` | `solver.py` | DFS＋バックトラッキングによる最長路探索 |

## 実行方法

```bash
# パイプで入力を渡す
echo "1, 2, 8.54
2, 3, 3.11
3, 1, 2.19
3, 4, 4
4, 1, 1.4" | python3 main.py

# ファイルから入力する場合
python3 main.py < input.txt
```

## 出力例

```
1
2
3
4
```

## アルゴリズム

**DFS（深さ優先探索）＋ バックトラッキング**

- 問題の種類：最長単純路問題（NP困難）
- 全始点から DFS を実行し、最長経路を記録
- 計算量：O(N!) 最悪ケース
