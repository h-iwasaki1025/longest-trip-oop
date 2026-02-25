"""
DFS（深さ優先探索）＋ バックトラッキングで最長単純路を探索する。
"""

from graph import RailwayGraph


class LongestPathSolver:
    def __init__(self, graph: RailwayGraph) -> None:
        self._graph = graph
        self._best_dist: float = -1.0
        self._best_path: list[int] = []

    def solve(self) -> tuple[list[int], float]:
        self._best_dist = -1.0
        self._best_path = []

        for start in self._graph.all_nodes:
            visited: set[int] = {start}
            self._dfs(start, visited, [start], 0.0)

        return self._best_path, self._best_dist

    def _dfs(
        self,
        node: int,
        visited: set[int],
        path: list[int],
        dist: float
    ) -> None:
        # 現在の経路が最長なら更新
        if dist > self._best_dist:
            self._best_dist = dist
            self._best_path = path[:]  # コピーして保存

        for neighbor, edge_dist in self._graph.neighbors(node):
            if neighbor not in visited:
                # 前進
                visited.add(neighbor)
                path.append(neighbor)

                self._dfs(neighbor, visited, path, dist + edge_dist)

                # バックトラック
                path.pop()
                visited.remove(neighbor)
