from src.core.input_reader import InputReader
from src.solutions.shared.parser import parse_key_value_pair


def parse_adjacency_list(
    input_reader: InputReader,
) -> dict[str, tuple[str, ...]]:
    pairs = parse_key_value_pair(input_reader)
    return {
        origin: tuple(destinations.split())
        for origin, destinations in pairs.items()
    }
