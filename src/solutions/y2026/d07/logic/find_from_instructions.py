from collections.abc import Sequence

import numpy as np

from src.solutions.shared.geometry import Vector2D
from src.solutions.y2026.d07.logic.location_instructions import (
    AtInstruction,
    BetweenInstruction,
    LocationInstruction,
    OffsetInstruction,
)


def _get_location_names(
    instructions: Sequence[LocationInstruction],
) -> list[str]:
    names: set[str] = set()
    for instruction in instructions:
        names.add(instruction.location_name)
        if isinstance(instruction, OffsetInstruction):
            names.add(instruction.reference_name)
        elif isinstance(instruction, BetweenInstruction):
            names.add(instruction.reference_a_name)
            names.add(instruction.reference_b_name)
    return sorted(names)


def _build_system(
    instructions: Sequence[LocationInstruction],
) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict[str, int]]:
    location_names = _get_location_names(instructions)
    location_indexes = {
        location_name: index
        for index, location_name in enumerate(location_names)
    }

    matrix = np.zeros((len(instructions), len(location_names)))
    rhs_x = np.zeros(len(instructions))
    rhs_y = np.zeros(len(instructions))

    for row, instruction in enumerate(instructions):
        location_index = location_indexes[instruction.location_name]

        if isinstance(instruction, AtInstruction):
            matrix[row, location_index] = 1
            rhs_x[row] = instruction.position.x
            rhs_y[row] = instruction.position.y
        elif isinstance(instruction, OffsetInstruction):
            matrix[row, location_index] = 1
            matrix[row, location_indexes[instruction.reference_name]] = -1
            rhs_x[row] = instruction.offset.x
            rhs_y[row] = instruction.offset.y
        elif isinstance(instruction, BetweenInstruction):
            matrix[row, location_index] = 2
            matrix[row, location_indexes[instruction.reference_a_name]] -= 1
            matrix[row, location_indexes[instruction.reference_b_name]] -= 1

    return matrix, rhs_x, rhs_y, location_indexes


def _solve_system(
    matrix: np.ndarray, rhs: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Solve both coordinate columns and return the matrix nullspace."""
    left_vectors, singular_values, right_vectors = np.linalg.svd(
        matrix, full_matrices=True
    )
    tolerance = (
        singular_values[0]
        * max(matrix.shape)
        * np.finfo(singular_values.dtype).eps
    )
    rank = int(np.count_nonzero(singular_values > tolerance))

    # One decomposition solves x/y together and identifies non-unique values.
    projected_rhs = left_vectors[:, :rank].T @ rhs
    scaled_rhs = projected_rhs / singular_values[:rank, np.newaxis]
    solutions = right_vectors[:rank, :].T @ scaled_rhs

    residual = matrix @ solutions - rhs
    if np.max(np.abs(residual)) > 1e-7:
        raise ValueError("Location instructions are inconsistent")

    null_vectors = right_vectors[rank:, :]
    return solutions, null_vectors


def find_from_instructions(
    instructions: Sequence[LocationInstruction],
) -> dict[str, Vector2D]:
    matrix, rhs_x, rhs_y, location_indexes = _build_system(instructions)
    rhs = np.column_stack((rhs_x, rhs_y))
    solutions, null_vectors = _solve_system(matrix, rhs)
    uniquely_defined = np.linalg.norm(null_vectors, axis=0) <= 1e-7

    positions: dict[str, Vector2D] = {}
    for location_name, index in location_indexes.items():
        if not uniquely_defined[index]:
            continue

        x, y = solutions[index]
        if not np.isclose(x, round(x)) or not np.isclose(y, round(y)):
            continue
        positions[location_name] = Vector2D(round(x), round(y))

    return positions
