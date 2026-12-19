import pytest

from src.solutions.shared.parser.grid_parser import parse_grid
from src.solutions.y2026.d03.logic.tree_squares import tree_squares


@pytest.mark.parametrize(
    ("pattern", "expected_count_grid_aligned", "expected_count_rotated"),
    [
        (
            """
            ...
            ...
            ...
            """,
            0,
            0,
        ),
        (
            """
            #...#
            .....
            .....
            .....
            #...#
            """,
            1,
            1,
        ),
        (
            """
            #.###
            .##.#
            ##.##
            .#.#.
            .##.#
            """,
            1,
            5,
        ),
        (
            """
            #####
            #####
            #####
            #####
            #####
            """,
            30,
            50,
        ),
    ],
)
def test_num_tree_squares(
    pattern, expected_count_grid_aligned, expected_count_rotated, input_reader
):
    reader = input_reader(pattern)
    char_grid = parse_grid(reader)
    squares = tree_squares(char_grid.positions("#"))
    assert len(squares) == expected_count_rotated
    grid_aligned = {s for s in squares if s.is_grid_aligned()}
    assert len(grid_aligned) == expected_count_grid_aligned
