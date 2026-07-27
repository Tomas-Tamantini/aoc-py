from dataclasses import dataclass
from typing import Iterator

from src.solutions.shared.geometry import Vector2D


@dataclass(frozen=True)
class Basin:
    low_point_height: int
    low_point_position: Vector2D
    size: int


class Heightmap:
    def __init__(self, heights: dict[Vector2D, int]):
        self._heights = heights
        self._already_mapped = set()

    def _is_unmapped_basin_position(self, position: Vector2D) -> bool:
        return (
            position in self._heights
            and self._heights[position] < 9
            and position not in self._already_mapped
        )

    def _build_basin(self, positions: set[Vector2D]) -> Basin:
        low_point_position = min(positions, key=lambda pos: self._heights[pos])
        low_point_height = self._heights[low_point_position]
        return Basin(
            low_point_height=low_point_height,
            low_point_position=low_point_position,
            size=len(positions),
        )

    def _find_basin(self, position: Vector2D) -> Basin:
        basin_positions = set()
        stack = [position]
        while stack:
            current_position = stack.pop()
            if current_position in self._already_mapped:
                continue
            self._already_mapped.add(current_position)
            basin_positions.add(current_position)
            for neighbor in current_position.neighbors():
                if self._is_unmapped_basin_position(neighbor):
                    stack.append(neighbor)
        return self._build_basin(basin_positions)

    def find_basins(self) -> Iterator[Basin]:
        self._already_mapped.clear()
        for position in self._heights:
            if self._is_unmapped_basin_position(position):
                yield self._find_basin(position)
