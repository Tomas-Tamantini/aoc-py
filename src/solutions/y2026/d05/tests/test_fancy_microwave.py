from src.solutions.y2026.d05.logic.fancy_microwave import (
    reachable_numbers_by_btn_presses,
    reachable_numbers_by_digit_cap,
)
from src.solutions.y2026.d05.logic.microwave_btns import (
    btn_append,
    btn_bksp,
    btn_divide,
    btn_multiply,
    btn_oct,
    btn_replace,
)

_btns = [
    btn_append(9),
    btn_multiply(9),
    btn_divide(2),
    btn_replace(1, 9),
    btn_oct(),
    btn_bksp(),
]


def test_reachable_numbers_by_btn_presses():
    numbers = set(
        reachable_numbers_by_btn_presses(_btns, max_button_presses=3)
    )
    assert sum(numbers) == 4268


def test_reachable_numbers_by_digit_cap():
    numbers = set(reachable_numbers_by_digit_cap(_btns, max_digit_cap=4))
    assert sum(numbers) == 35332647
