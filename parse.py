import sys
from graph import RailwayGraph


class InputParser:
    """
    入力フォーマット（1行ずつ）:
        始点ID(整数), 終点ID(整数), 距離(浮動小数点数)
    """

    def parse(self, text: str) -> RailwayGraph:
        graph = RailwayGraph()
        for line in text.split('\n'):
            self._parse_line(line, graph)
        return graph

    def parse_stdin(self) -> RailwayGraph:
        return self.parse(sys.stdin.read())

    def _parse_line(self, line: str, graph: RailwayGraph) -> None:
        line = line.strip()
        if not line:
            return  # 空行はスキップ

        parts = line.split(',')
        if len(parts) != 3:
            return  # 3要素でなければスキップ

        try:
            u    = int(parts[0].strip())
            v    = int(parts[1].strip())
            dist = float(parts[2].strip())
        except ValueError:
            return  # 数値変換に失敗したらスキップ

        graph.add_edge(u, v, dist)
