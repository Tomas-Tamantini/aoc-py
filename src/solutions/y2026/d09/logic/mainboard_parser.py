from src.core.input_reader import InputReader
from src.solutions.shared.parser import parse_grid
from src.solutions.y2026.d09.logic.mainboard import Mainboard
from src.solutions.y2026.d09.logic.mainboard_tile import (
    DAMAGED_TRACE,
    DL_TRACE,
    OBSTRUCTION,
    RD_TRACE,
    RL_TRACE,
    UD_TRACE,
    UL_TRACE,
    UR_TRACE,
)


def parse_mainboard(input_reader: InputReader) -> Mainboard:
    grid = parse_grid(input_reader, y_grows_down=False)
    tiles = dict()
    symbols = {
        "#": OBSTRUCTION,
        ".": DAMAGED_TRACE,
        "|": UD_TRACE,
        "-": RL_TRACE,
        "F": RD_TRACE,
        "7": DL_TRACE,
        "L": UR_TRACE,
        "J": UL_TRACE,
    }
    for symbol, trace in symbols.items():
        for position in grid.positions(symbol):
            tiles[position] = trace
    return Mainboard(tiles)
