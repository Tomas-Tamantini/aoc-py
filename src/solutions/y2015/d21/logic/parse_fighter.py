from src.core.io_handler import InputReader
from src.solutions.shared.parser import parse_key_value_pair
from src.solutions.y2015.d21.logic.fighter import Fighter


def parse_fighter(reader: InputReader) -> Fighter:
    kwargs = {
        key.lower().replace(" ", "_"): int(value)
        for key, value in parse_key_value_pair(reader).items()
    }
    return Fighter(**kwargs)
