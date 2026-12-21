from src.core.io_handler import IOHandler
from src.solutions.shared.geometry import Vector2D
from src.solutions.y2026.d06.logic.parser import parse_undirected_graph
from src.solutions.y2026.d06.logic.untangled_grid import (
    reposition_light,
    untangle_light_grid,
)


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 6

    graph = parse_undirected_graph(io_handler.input_reader(*prob_id))

    grid = untangle_light_grid(graph)
    center_cell = grid.center_cell()

    io_handler.write_result(*prob_id, part=1, result=center_cell)

    new_pos = reposition_light(
        cell=2026,
        original_grid=grid,
        pinned_down_positions={
            1: Vector2D(47, 30),
            2: Vector2D(29, 59),
            3: Vector2D(56, 35),
        },
    )
    io_handler.write_result(
        *prob_id, part=2, result=f"{new_pos.x},{new_pos.y}"
    )
