import pytest

from src.solutions.shared.geometry import Vector2D
from src.solutions.y2026.d07.logic.find_from_instructions import (
    find_from_instructions,
)
from src.solutions.y2026.d07.logic.location_instructions import (
    AtInstruction,
    BetweenInstruction,
    LocationInstruction,
    OffsetInstruction,
)


@pytest.fixture
def instructions() -> list[LocationInstruction]:
    return [
        AtInstruction(location_name="A", position=Vector2D(10606, 13707)),
        OffsetInstruction(
            location_name="B", reference_name="A", offset=Vector2D(17, -161)
        ),
        OffsetInstruction(
            location_name="C", reference_name="D", offset=Vector2D(-91, 60)
        ),
        AtInstruction(location_name="E", position=Vector2D(10379, 13888)),
        OffsetInstruction(
            location_name="G", reference_name="H", offset=Vector2D(0, 0)
        ),
        BetweenInstruction(
            location_name="SHOVEL", reference_a_name="F", reference_b_name="C"
        ),
        AtInstruction(location_name="F", position=Vector2D(9960, 13817)),
        BetweenInstruction(
            location_name="D", reference_a_name="E", reference_b_name="B"
        ),
    ]


def test_find_from_instructions(instructions):
    assert find_from_instructions(
        location_name="SHOVEL", instructions=instructions
    ) == Vector2D(10185, 13797)
