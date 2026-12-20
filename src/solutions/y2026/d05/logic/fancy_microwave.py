from typing import Iterator

from src.solutions.shared.graph.dfs import dfs
from src.solutions.y2026.d05.logic.microwave_btns import MicrowaveButton


def reachable_numbers_by_btn_presses(
    buttons: list[MicrowaveButton], max_button_presses: int
) -> Iterator[int]:
    def neighbors(
        state: tuple[int, int],
    ) -> Iterator[tuple[int, int]]:
        current_value, presses_left = state
        if presses_left == 0:
            return
        for button in buttons:
            yield button(current_value), presses_left - 1

    start_state = 0, max_button_presses
    for current_value, presses_left in dfs(start_state, neighbors):
        if presses_left == 0:
            yield current_value


def reachable_numbers_by_digit_cap(
    buttons: list[MicrowaveButton], max_digit_cap: int
) -> Iterator[int]:
    def neighbors(current_value: int) -> Iterator[int]:
        if len(str(abs(current_value))) > max_digit_cap:
            return
        for button in buttons:
            new_value = button(current_value)
            if len(str(abs(new_value))) <= max_digit_cap:
                yield new_value

    for current_value in dfs(0, neighbors):
        if len(str(abs(current_value))) <= max_digit_cap:
            yield current_value
