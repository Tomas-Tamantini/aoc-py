from copy import deepcopy

from src.solutions.shared.graph import UndirectedGraph


class TangledGrid(UndirectedGraph[int]):
    def center_cell(self) -> int:
        # Remove border layers until single cell is left
        adjacencies = deepcopy(self._adjacencies)
        cells = set(adjacencies.keys())
        while len(cells) > 1:
            border_layer = {c for c in cells if len(adjacencies[c]) <= 3}
            for border_cell in border_layer:
                cells.remove(border_cell)
                for neighbor in adjacencies[border_cell]:
                    adjacencies[neighbor].remove(border_cell)
                del adjacencies[border_cell]
        return cells.pop()
