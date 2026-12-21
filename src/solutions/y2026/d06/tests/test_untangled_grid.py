import pytest

from src.solutions.shared.geometry import Vector2D
from src.solutions.shared.graph import UndirectedGraph
from src.solutions.y2026.d06.logic.untangled_grid import (
    reposition_light,
    untangle_light_grid,
)


@pytest.fixture
def untangled_grid():
    graph = UndirectedGraph[int]()
    graph.add_edge(7, 8)
    graph.add_edge(6, 9)
    graph.add_edge(6, 8)
    graph.add_edge(1, 4)
    graph.add_edge(1, 6)
    graph.add_edge(5, 7)
    graph.add_edge(5, 6)
    graph.add_edge(5, 2)
    graph.add_edge(9, 2)
    graph.add_edge(9, 4)
    graph.add_edge(3, 1)
    graph.add_edge(8, 3)

    return untangle_light_grid(graph)


def test_untangled_grid_yields_center_cell(untangled_grid):
    assert untangled_grid.center_cell() == 6


def test_tangled_grid_can_be_pinned_down(untangled_grid):
    new_pos = reposition_light(
        cell=7,
        original_grid=untangled_grid,
        pinned_down_positions={
            1: Vector2D(11, 20),
            2: Vector2D(10, 22),
            3: Vector2D(12, 20),
        },
    )
    assert new_pos == Vector2D(12, 22)
