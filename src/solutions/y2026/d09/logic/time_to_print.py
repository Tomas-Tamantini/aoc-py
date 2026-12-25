from src.solutions.y2026.d09.logic.mainboard import Mainboard
from src.solutions.y2026.d09.logic.mainboard_tile import (
    DL_TRACE,
    RD_TRACE,
    RL_TRACE,
    UD_TRACE,
    UL_TRACE,
    UR_TRACE,
    MainboardTile,
)


def _tile_base_print_time(tile: MainboardTile) -> int:  # noqa: PLR0911
    if tile == UD_TRACE:
        return 2
    elif tile == RL_TRACE:
        return 3
    elif tile == RD_TRACE:
        return 5
    elif tile == DL_TRACE:
        return 7
    elif tile == UR_TRACE:
        return 11
    elif tile == UL_TRACE:
        return 13
    else:
        return 0


def time_to_print(mainboard: Mainboard) -> int:
    total = 0
    for pos, tile in mainboard.tiles.items():
        position_factor = 1 + (mainboard.max_y - pos.y) + 1000 * pos.x
        total += _tile_base_print_time(tile) * position_factor
    return total
