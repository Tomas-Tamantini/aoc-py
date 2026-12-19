from src.core.io_handler import IOHandler
from src.solutions.y2026.d05.logic.fancy_microwave import reachable_numbers
from src.solutions.y2026.d05.logic.parser import parse_microwave_btns


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 5

    btns = list(parse_microwave_btns(io_handler.input_reader(*prob_id)))

    reachable = set(reachable_numbers(btns, max_button_presses=3))

    io_handler.write_result(*prob_id, part=1, result=sum(reachable))
    io_handler.write_result(*prob_id, part=2, result="not implemented")
