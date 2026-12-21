from dataclasses import dataclass
from typing import Callable, Protocol

from src.solutions.shared.geometry import Vector2D


class LocationInstruction(Protocol):
    @property
    def location_name(self) -> str: ...

    def calculate_position(
        self, get_reference_position: Callable[[str], Vector2D]
    ) -> Vector2D: ...


@dataclass
class AtInstruction:
    location_name: str
    position: Vector2D

    def calculate_position(
        self, get_reference_position: Callable[[str], Vector2D]
    ) -> Vector2D:
        return self.position


@dataclass
class OffsetInstruction:
    location_name: str
    reference_name: str
    offset: Vector2D

    def calculate_position(
        self, get_reference_position: Callable[[str], Vector2D]
    ) -> Vector2D:
        return get_reference_position(self.reference_name) + self.offset


@dataclass
class BetweenInstruction:
    location_name: str
    reference_a_name: str
    reference_b_name: str

    def calculate_position(
        self, get_reference_position: Callable[[str], Vector2D]
    ) -> Vector2D:
        return (
            get_reference_position(self.reference_a_name)
            + get_reference_position(self.reference_b_name)
        ) // 2
