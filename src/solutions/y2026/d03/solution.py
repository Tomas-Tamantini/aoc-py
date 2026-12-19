from src.core.io_handler import IOHandler
from src.solutions.shared.parser.grid_parser import parse_grid
from src.solutions.y2026.d03.logic.tree_squares import num_tree_squares


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 3

    reader = io_handler.input_reader(*prob_id)
    grid = parse_grid(reader)
    tree_positions = grid.positions("#")

    num_grid_aligned = num_tree_squares(tree_positions, allow_rotated=False)
    io_handler.write_result(*prob_id, part=1, result=num_grid_aligned)

    num_rotated = num_tree_squares(tree_positions, allow_rotated=True)
    io_handler.write_result(*prob_id, part=2, result=num_rotated)
