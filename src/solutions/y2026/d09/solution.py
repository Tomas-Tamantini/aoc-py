from src.core.io_handler import IOHandler
from src.solutions.y2026.d09.logic.mainboard_deduction import deduce_mainboard
from src.solutions.y2026.d09.logic.mainboard_parser import parse_mainboard
from src.solutions.y2026.d09.logic.time_to_print import time_to_print


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 9

    mainboard = parse_mainboard(io_handler.input_reader(*prob_id))
    deduced = deduce_mainboard(mainboard)
    print_time = time_to_print(deduced)

    io_handler.write_result(*prob_id, part=1, result=print_time)
    io_handler.write_result(*prob_id, part=2, result="not implemented")
