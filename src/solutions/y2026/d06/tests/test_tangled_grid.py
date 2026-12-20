from src.solutions.y2026.d06.logic.tangled_grid import TangledGrid


def test_tangled_grid_yields_center_cell():
    grid = TangledGrid()
    grid.add_edge(7, 8)
    grid.add_edge(6, 9)
    grid.add_edge(6, 8)
    grid.add_edge(1, 4)
    grid.add_edge(1, 6)
    grid.add_edge(5, 7)
    grid.add_edge(5, 6)
    grid.add_edge(5, 2)
    grid.add_edge(9, 2)
    grid.add_edge(9, 4)
    grid.add_edge(3, 1)
    grid.add_edge(8, 3)

    assert grid.center_cell() == 6
