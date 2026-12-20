from src.core.io_handler import IOHandler
from src.solutions.y2026.d06.logic.parser import parse_tangled_grid


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 6

    grid = parse_tangled_grid(io_handler.input_reader(*prob_id))
    center_cell = grid.center_cell()

    io_handler.write_result(*prob_id, part=1, result=center_cell)
    io_handler.write_result(*prob_id, part=2, result="not implemented")
