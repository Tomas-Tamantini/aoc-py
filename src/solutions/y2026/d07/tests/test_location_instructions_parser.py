import pytest

from src.solutions.shared.geometry import Vector2D
from src.solutions.y2026.d07.logic.location_instructions import (
    AtInstruction,
    BetweenInstruction,
    OffsetInstruction,
)
from src.solutions.y2026.d07.logic.location_instructions_parser import (
    parse_location_instructions,
)


@pytest.fixture
def reader(input_reader):
    return input_reader(
        """
        A is at 10606,13707
        B is +17,-161 from A
        SHOVEL is between F and C
        """
    )


def test_parse_location_instructions(reader):
    instructions = list(parse_location_instructions(reader))
    assert instructions == [
        AtInstruction(location_name="A", position=Vector2D(10606, 13707)),
        OffsetInstruction(
            location_name="B", reference_name="A", offset=Vector2D(17, -161)
        ),
        BetweenInstruction(
            location_name="SHOVEL", reference_a_name="F", reference_b_name="C"
        ),
    ]
