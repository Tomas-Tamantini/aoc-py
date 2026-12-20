from src.core.io_handler import IOHandler
from src.solutions.y2026.d05.logic.fancy_microwave import (
    reachable_numbers_by_btn_presses,
    reachable_numbers_by_digit_cap,
)
from src.solutions.y2026.d05.logic.parser import parse_microwave_btns


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 5

    btns = list(parse_microwave_btns(io_handler.input_reader(*prob_id)))

    reachable_by_btn_presses = set(
        reachable_numbers_by_btn_presses(btns, max_button_presses=3)
    )
    io_handler.write_result(
        *prob_id, part=1, result=sum(reachable_by_btn_presses)
    )

    reachable_by_digit_cap = set(
        reachable_numbers_by_digit_cap(btns, max_digit_cap=4)
    )
    io_handler.write_result(
        *prob_id, part=2, result=sum(reachable_by_digit_cap)
    )
