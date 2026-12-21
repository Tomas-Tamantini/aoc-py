from typing import Iterator

from src.core.input_reader import InputReader
from src.solutions.shared.geometry import Vector2D
from src.solutions.y2026.d07.logic.location_instructions import (
    AtInstruction,
    BetweenInstruction,
    LocationInstruction,
    OffsetInstruction,
)


def _parse_vector(vector_str) -> Vector2D:
    parts = vector_str.split(",")
    return Vector2D(int(parts[0]), int(parts[1]))


def _parse_location_instruction(line: str) -> LocationInstruction:
    parts = line.split()
    if parts[2] == "at":
        return AtInstruction(
            location_name=parts[0], position=_parse_vector(parts[-1])
        )
    elif parts[3] == "from":
        return OffsetInstruction(
            location_name=parts[0],
            reference_name=parts[-1],
            offset=_parse_vector(parts[2]),
        )
    else:
        return BetweenInstruction(
            location_name=parts[0],
            reference_a_name=parts[3],
            reference_b_name=parts[-1],
        )


def parse_location_instructions(
    input_reader: InputReader,
) -> Iterator[LocationInstruction]:
    for line in input_reader.read_stripped_lines():
        yield _parse_location_instruction(line)
