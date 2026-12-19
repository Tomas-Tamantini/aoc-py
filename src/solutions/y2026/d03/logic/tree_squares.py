from dataclasses import dataclass
from itertools import combinations
from typing import Optional

from src.core.progress_monitor import ProgressMonitor
from src.solutions.shared.geometry.vector_2d import Vector2D


@dataclass(frozen=True)
class _Square:
    corners: tuple[Vector2D, ...]

    def is_grid_aligned(self) -> bool:
        xs = {corner.x for corner in self.corners}
        ys = {corner.y for corner in self.corners}
        return len(xs) == 2 and len(ys) == 2


def tree_squares(
    tree_positions: set[Vector2D],
    progress_monitor: Optional[ProgressMonitor] = None,
) -> set[_Square]:
    squares = set()
    total_pairs = len(tree_positions) * (len(tree_positions) - 1) // 2
    steps = range(total_pairs)
    if progress_monitor:
        steps = progress_monitor.track(steps)

    for _, (p1, p2) in zip(steps, combinations(tree_positions, 2)):
        delta = p2 - p1
        p3 = Vector2D(p1.x - delta.y, p1.y + delta.x)
        p4 = Vector2D(p2.x - delta.y, p2.y + delta.x)
        if p3 in tree_positions and p4 in tree_positions:
            sorted_corners = tuple(sorted([p1, p2, p3, p4]))
            squares.add(_Square(sorted_corners))
    return squares
