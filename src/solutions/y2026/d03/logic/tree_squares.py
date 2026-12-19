from dataclasses import dataclass
from itertools import combinations

from src.solutions.shared.geometry.vector_2d import Vector2D


@dataclass(frozen=True)
class _Square:
    corners: tuple[Vector2D, ...]


def num_tree_squares(
    tree_positions: set[Vector2D], allow_rotated: bool
) -> int:
    squares = set()
    for p1, p2 in combinations(tree_positions, 2):
        delta = p2 - p1
        p3 = Vector2D(p1.x - delta.y, p1.y + delta.x)
        p4 = Vector2D(p2.x - delta.y, p2.y + delta.x)
        if p3 in tree_positions and p4 in tree_positions:
            if allow_rotated or (delta.x == 0 or delta.y == 0):
                sorted_corners = tuple(sorted([p1, p2, p3, p4]))
                squares.add(_Square(sorted_corners))
    return len(squares)
