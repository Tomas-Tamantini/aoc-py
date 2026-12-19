from src.core.io_handler import IOHandler
from src.solutions.shared.parser.grid_parser import parse_grid
from src.solutions.y2026.d03.logic.tree_squares import tree_squares


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 3

    reader = io_handler.input_reader(*prob_id)
    grid = parse_grid(reader)
    tree_positions = grid.positions("#")

    squares = tree_squares(
        tree_positions,
        progress_monitor=io_handler.progress_monitor(*prob_id, part=2),
    )

    num_grid_aligned = len({s for s in squares if s.is_grid_aligned()})
    io_handler.write_result(*prob_id, part=1, result=num_grid_aligned)

    num_rotated = len(squares)
    io_handler.write_result(*prob_id, part=2, result=num_rotated)
