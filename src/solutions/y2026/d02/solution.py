from src.core.io_handler import IOHandler
from src.solutions.y2026.d02.logic.robot_distance import (
    maximum_distance,
    robot_distance,
)


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 2

    instructions = next(
        io_handler.input_reader(*prob_id).read_stripped_lines()
    )
    pattern = "roygbv"

    dist = robot_distance(pattern, instructions)
    io_handler.write_result(*prob_id, part=1, result=dist)

    max_dist = maximum_distance(pattern, instructions)
    io_handler.write_result(*prob_id, part=2, result=max_dist)
