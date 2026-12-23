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


def test_find_from_instructions():
    instructions: list[LocationInstruction] = [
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
    positions = find_from_instructions(instructions)

    assert positions["SHOVEL"] == Vector2D(10185, 13797)


def test_find_from_instructions_with_duplicate_definitions():
    instructions = [
        AtInstruction(location_name="A", position=Vector2D(10, 20)),
        OffsetInstruction(
            location_name="A", reference_name="B", offset=Vector2D(2, -3)
        ),
        OffsetInstruction(
            location_name="B", reference_name="C", offset=Vector2D(4, 5)
        ),
        AtInstruction(location_name="C", position=Vector2D(4, 18)),
    ]

    positions = find_from_instructions(instructions)

    assert positions["A"] == Vector2D(10, 20)
    assert positions["B"] == Vector2D(8, 23)
    assert positions["C"] == Vector2D(4, 18)


def test_find_from_instructions_rejects_inconsistent_definitions():
    instructions = [
        AtInstruction(location_name="A", position=Vector2D(10, 20)),
        AtInstruction(location_name="A", position=Vector2D(11, 20)),
    ]

    with pytest.raises(ValueError, match="inconsistent"):
        find_from_instructions(instructions)
