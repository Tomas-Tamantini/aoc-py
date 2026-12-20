from typing import Iterator

from src.core.io_handler import InputReader
from src.solutions.y2026.d06.logic.tangled_grid import TangledGrid


def _parse_tangled_grid_connections(
    connection_str: str,
) -> Iterator[tuple[int, int]]:
    parts = connection_str.split("-")
    origin = int(parts[0])
    for dest_str in parts[1].split(","):
        destination = int(dest_str)
        yield origin, destination


def parse_tangled_grid(input_reader: InputReader) -> TangledGrid:
    grid = TangledGrid()
    for line in input_reader.read_stripped_lines():
        for connection in _parse_tangled_grid_connections(line):
            grid.add_edge(*connection)

    return grid
