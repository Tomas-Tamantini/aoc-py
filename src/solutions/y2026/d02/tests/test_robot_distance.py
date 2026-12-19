import pytest

from src.solutions.y2026.d02.logic.robot_distance import (
    maximum_distance,
    robot_distance,
)


@pytest.mark.parametrize(
    ("program", "expected_distance"),
    [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_robot_distance(program, expected_distance):
    repeating_pattern = "roygbv"
    distance = robot_distance(repeating_pattern, program)
    assert distance == expected_distance


@pytest.mark.parametrize(
    ("program", "expected_distance"),
    [
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_robot_maximum_distance(program, expected_distance):
    repeating_pattern = "roygbv"
    distance = maximum_distance(repeating_pattern, program)
    assert distance == expected_distance
