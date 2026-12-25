from src.solutions.shared.geometry import Vector2D
from src.solutions.y2026.d09.logic.mainboard_tile import MainboardTile


class Mainboard:
    def __init__(self, tiles: dict[Vector2D, MainboardTile]):
        self._tiles = tiles
        self._max_y = max(pos.y for pos in tiles)

    @property
    def max_y(self) -> int:
        return self._max_y

    @property
    def tiles(self) -> dict[Vector2D, MainboardTile]:
        return self._tiles
