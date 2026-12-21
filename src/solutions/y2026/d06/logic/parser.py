from typing import Iterator

from src.core.io_handler import InputReader
from src.solutions.shared.graph import UndirectedGraph


def _parse_graph_edges(
    connection_str: str,
) -> Iterator[tuple[int, int]]:
    parts = connection_str.split("-")
    origin = int(parts[0])
    for dest_str in parts[1].split(","):
        destination = int(dest_str)
        yield origin, destination


def parse_undirected_graph(input_reader: InputReader) -> UndirectedGraph:
    graph = UndirectedGraph[int]()
    for line in input_reader.read_stripped_lines():
        for edge in _parse_graph_edges(line):
            graph.add_edge(*edge)

    return graph
