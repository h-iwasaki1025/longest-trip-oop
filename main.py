import sys
from parse import InputParser
from solve import LongestPathSolver


def main() -> None:
    # ① 入力を解析してグラフを構築
    parser = InputParser()
    graph = parser.parse_stdin()

    if not graph.all_nodes:
        print("入力が読み込めませんでした。", file=sys.stderr)
        sys.exit(1)

    # ② 最長経路を探索
    solver = LongestPathSolver(graph)
    path, total_dist = solver.solve()

    # ③ 結果を出力（駅IDを改行区切りで）
    for node_id in path:
        print(node_id)

    # デバッグ情報は標準エラーへ（提出時の stdout には影響しない）
    print(f"[情報] 最長距離: {total_dist:.4f}", file=sys.stderr)
    print(f"[情報] 経路: {' -> '.join(map(str, path))}", file=sys.stderr)


if __name__ == '__main__':
    main()
