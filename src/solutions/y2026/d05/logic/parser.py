from typing import Iterator

from src.core.io_handler import InputReader
from src.solutions.y2026.d05.logic.microwave_btns import (
    MicrowaveButton,
    btn_append,
    btn_bksp,
    btn_divide,
    btn_multiply,
    btn_oct,
    btn_replace,
)


def _parse_microwave_btn(btn_str: str) -> MicrowaveButton:
    content = btn_str[1:-1]
    if content.isdigit():
        return btn_append(int(content))
    elif content.startswith("*") and content[1:].isdigit():
        return btn_multiply(int(content[1:]))
    elif content.startswith("/") and content[1:].isdigit():
        return btn_divide(int(content[1:]))
    elif "->" in content:
        old_digit, new_digit = map(int, content.split("->"))
        return btn_replace(old_digit, new_digit)
    elif content == "oct":
        return btn_oct()
    elif content == "bksp":
        return btn_bksp()
    else:
        raise ValueError(f"Invalid microwave button: {btn_str}")


def parse_microwave_btns(
    input_reader: InputReader,
) -> Iterator[MicrowaveButton]:
    for btn_str in input_reader.read_input().split(" "):
        yield _parse_microwave_btn(btn_str)
