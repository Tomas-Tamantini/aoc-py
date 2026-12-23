from src.core.io_handler import IOHandler
from src.solutions.y2026.d07.logic.find_from_instructions import (
    find_from_instructions,
)
from src.solutions.y2026.d07.logic.location_instructions_parser import (
    parse_location_instructions,
)


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 7

    instructions = list(
        parse_location_instructions(io_handler.input_reader(*prob_id))
    )
    positions = find_from_instructions(instructions)

    shovel = positions["SHOVEL"]
    io_handler.write_result(*prob_id, part=1, result=f"{shovel.x},{shovel.y}")

    barrel = positions["X"]
    io_handler.write_result(*prob_id, part=2, result=f"{barrel.x},{barrel.y}")
