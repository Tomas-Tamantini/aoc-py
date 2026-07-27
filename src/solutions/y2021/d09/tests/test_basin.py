from src.solutions.shared.geometry import Vector2D
from src.solutions.y2021.d09.logic.basin import Basin, Heightmap


def test_all_basins_are_yielded():
    raw_heightmap = (
        "2199943210\n3987894921\n9856789892\n8767896789\n9899965678"
    )
    heightmap = Heightmap(
        {
            Vector2D(x, y): int(value)
            for y, line in enumerate(raw_heightmap.splitlines())
            for x, value in enumerate(line)
        }
    )
    basins = set(heightmap.find_basins())
    assert basins == {
        Basin(low_point_position=Vector2D(1, 0), low_point_height=1, size=3),
        Basin(low_point_position=Vector2D(9, 0), low_point_height=0, size=9),
        Basin(low_point_position=Vector2D(2, 2), low_point_height=5, size=14),
        Basin(low_point_position=Vector2D(6, 4), low_point_height=5, size=9),
    }
