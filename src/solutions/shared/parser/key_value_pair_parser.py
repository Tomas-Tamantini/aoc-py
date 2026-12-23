from typing import TypeVar

from src.core.input_reader import InputReader

T = TypeVar("T")


def parse_key_value_pair(
    input_reader: InputReader, separator: str = ":"
) -> dict[str, str]:
    result = dict()
    for line in input_reader.read_stripped_lines():
        parts = line.split(separator)
        result[parts[0].strip()] = parts[1].strip()
    return result
