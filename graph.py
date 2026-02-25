from collections import defaultdict
from typing import Iterator


class RailwayGraph:
    def __init__(self) -> None:
        # _adj[node] = [(隣接ノード, 距離), ...]
        self._adj: dict[int, list[tuple[int, float]]] = defaultdict(list)
        self._nodes: set[int] = set()

    def add_edge(self, u: int, v: int, dist: float) -> None:
        self._adj[u].append((v, dist))
        self._adj[v].append((u, dist))
        self._nodes.add(u)
        self._nodes.add(v)

    def neighbors(self, node: int) -> list[tuple[int, float]]:
        return self._adj[node]

    @property
    def all_nodes(self) -> set[int]:
        return self._nodes

    def __repr__(self) -> str:
        lines = [f"RailwayGraph ({len(self._nodes)} nodes, edges:)"]
        for node in sorted(self._nodes):
            for neighbor, dist in self._adj[node]:
                if neighbor > node:
                    lines.append(f"  {node} --{dist}-- {neighbor}")
        return "\n".join(lines)
