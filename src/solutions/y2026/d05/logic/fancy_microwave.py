from typing import Iterator

from src.solutions.y2026.d05.logic.microwave_btns import MicrowaveButton


def reachable_numbers(
    buttons: list[MicrowaveButton], max_button_presses: int
) -> Iterator[int]:
    def dfs(current_value: int, presses_left: int) -> Iterator[int]:
        if presses_left == 0:
            yield current_value
            return

        for button in buttons:
            new_value = button(current_value)
            yield from dfs(new_value, presses_left - 1)

    yield from dfs(0, max_button_presses)
