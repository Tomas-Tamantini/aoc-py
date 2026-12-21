from collections import deque

from src.solutions.shared.geometry import Direction, Vector2D
from src.solutions.shared.graph import UndirectedGraph


class UntangledGrid:
    def __init__(self, cells_positions: dict[int, Vector2D]):
        self._cells_positions = cells_positions

    def position(self, cell: int) -> Vector2D:
        return self._cells_positions[cell]

    def center_cell(self) -> int:
        center_pos = sum(
            self._cells_positions.values(), Vector2D(0, 0)
        ) // len(self._cells_positions)
        return next(
            cell
            for cell, pos in self._cells_positions.items()
            if pos == center_pos
        )


def _corner_cell(graph: UndirectedGraph[int]) -> int:
    for node in graph.nodes():
        if len(set(graph.neighbors(node))) <= 2:
            return node
    raise ValueError("Graph is not square grid")


def _position_to_place(
    cell: int,
    other_positions: dict[int, Vector2D],
    graph: UndirectedGraph[int],
) -> Vector2D:
    # Place 1st cell at origin, 2nd above it, and 3rd to its right
    if len(other_positions) == 0:
        return Vector2D(0, 0)
    elif len(other_positions) == 1:
        return Vector2D(0, 1)
    elif len(other_positions) == 2:
        return Vector2D(1, 0)
    # Place next cells according to neighbors below and to the left
    neighbor_positions = [
        other_positions[neighbor]
        for neighbor in graph.neighbors(cell)
        if neighbor in other_positions
    ]
    if len(neighbor_positions) == 1:
        neighbor_pos = neighbor_positions[0]
        if neighbor_pos.x == 0:
            return neighbor_pos.move(Direction.UP)
        else:
            return neighbor_pos.move(Direction.RIGHT)
    elif len(neighbor_positions) == 2:
        return (sum(neighbor_positions, Vector2D(1, 1))) // 2
    else:
        raise ValueError("Graph is not square grid")


def untangle_light_grid(graph: UndirectedGraph) -> UntangledGrid:
    cells_positions: dict[int, Vector2D] = dict()
    queue = deque()
    queue.append(_corner_cell(graph))
    while queue:
        cell = queue.popleft()
        if cell in cells_positions:
            continue
        cells_positions[cell] = _position_to_place(
            cell, cells_positions, graph
        )
        for neighbor in graph.neighbors(cell):
            queue.append(neighbor)
    return UntangledGrid(cells_positions)


def reposition_light(
    cell: int,
    original_grid: UntangledGrid,
    pinned_down_positions: dict[int, Vector2D],
) -> Vector2D:
    cell_a, new_pos_a = pinned_down_positions.popitem()
    cell_b, new_pos_b = pinned_down_positions.popitem()
    cell_c, new_pos_c = pinned_down_positions.popitem()
    old_pos_a = original_grid.position(cell_a)
    old_pos_b = original_grid.position(cell_b)
    old_pos_c = original_grid.position(cell_c)
    d_ba = old_pos_b - old_pos_a
    d_ca = old_pos_c - old_pos_a
    delta = original_grid.position(cell) - old_pos_a
    det = d_ba.x * d_ca.y - d_ca.x * d_ba.y
    alpha = d_ca.y * delta.x - d_ca.x * delta.y
    beta = -d_ba.y * delta.x + d_ba.x * delta.y
    return (
        det * new_pos_a
        + alpha * (new_pos_b - new_pos_a)
        + beta * (new_pos_c - new_pos_a)
    ) // det
