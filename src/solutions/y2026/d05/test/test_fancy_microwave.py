from src.solutions.y2026.d05.logic.fancy_microwave import reachable_numbers
from src.solutions.y2026.d05.logic.microwave_btns import (
    btn_append,
    btn_bksp,
    btn_divide,
    btn_multiply,
    btn_oct,
    btn_replace,
)


def test_reachable_numbers_fancy_microwave():
    buttons = [
        btn_append(9),
        btn_multiply(9),
        btn_divide(2),
        btn_replace(1, 9),
        btn_oct(),
        btn_bksp(),
    ]
    numbers = set(reachable_numbers(buttons, max_button_presses=3))
    assert sum(numbers) == 4268
