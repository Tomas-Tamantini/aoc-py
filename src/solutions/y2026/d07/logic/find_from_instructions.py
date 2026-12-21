from functools import partial

from src.solutions.shared.geometry import Vector2D
from src.solutions.y2026.d07.logic.location_instructions import (
    LocationInstruction,
)


def _find_from_instructions_recursive(
    location_name: str,
    instructions_dict: dict[str, LocationInstruction],
    memoized: dict[str, Vector2D],
) -> Vector2D:
    if location_name in memoized:
        return memoized[location_name]

    instruction = instructions_dict[location_name]
    result = instruction.calculate_position(
        get_reference_position=partial(
            _find_from_instructions_recursive,
            instructions_dict=instructions_dict,
            memoized=memoized,
        )
    )
    memoized[location_name] = result
    return result


def find_from_instructions(
    location_name: str, instructions: list[LocationInstruction]
) -> Vector2D:
    instructions_dict = {
        instruction.location_name: instruction for instruction in instructions
    }
    memoized = dict()
    return _find_from_instructions_recursive(
        location_name, instructions_dict, memoized
    )
