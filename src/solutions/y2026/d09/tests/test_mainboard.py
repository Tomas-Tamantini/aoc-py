import pytest

from src.solutions.y2026.d09.logic.mainboard_deduction import deduce_mainboard
from src.solutions.y2026.d09.logic.mainboard_parser import parse_mainboard
from src.solutions.y2026.d09.logic.time_to_print import time_to_print


@pytest.fixture
def small_board(input_reader):
    board_str = """
                F-7
                |#|
                L-J
                """
    return parse_mainboard(input_reader(board_str))


@pytest.fixture
def large_board(input_reader):
    board_str = """
                ..........
                .|.F..|...
                ..|....-..
                ...L.F-..J
                L...#...-.
                .....-...|
                ..7#L..|..
                |.........
                ..||..-.-.
                ..........
                """
    return parse_mainboard(input_reader(board_str))


def test_mainboard_time_to_print(small_board):
    assert time_to_print(small_board) == 50104


def test_mainboard_deduction(large_board):
    deduced = deduce_mainboard(large_board)
    assert time_to_print(deduced) == 1853455
