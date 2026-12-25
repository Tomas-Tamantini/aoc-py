from collections import Counter
from copy import deepcopy

from src.solutions.shared.geometry import Direction, Turn, Vector2D
from src.solutions.y2026.d09.logic.mainboard import Mainboard
from src.solutions.y2026.d09.logic.mainboard_tile import (
    DAMAGED_TRACE,
    MainboardTile,
    Trace,
)


def _deduced_trace_tile(
    pos: Vector2D, other_tiles: dict[Vector2D, MainboardTile]
) -> MainboardTile:
    tile = {d: Trace.UNKNOWN for d in Direction}
    for direction in tile:
        neighbor = pos.move(direction)
        if neighbor not in other_tiles:
            tile[direction] = Trace.DISCONNECTED
        else:
            reverse_direction = direction.turn(Turn.U_TURN)
            tile[direction] = other_tiles[neighbor][reverse_direction]

    count = Counter(tile.values())
    if count[Trace.CONNECTED] == 2:
        return {
            d: trace if trace == Trace.CONNECTED else Trace.DISCONNECTED
            for d, trace in tile.items()
        }
    elif count[Trace.DISCONNECTED] == 2:
        return {
            d: trace if trace == Trace.DISCONNECTED else Trace.CONNECTED
            for d, trace in tile.items()
        }
    else:
        return DAMAGED_TRACE


def deduce_mainboard(original_board: Mainboard) -> Mainboard:
    new_tiles = deepcopy(original_board.tiles)
    damaged_stack = [
        pos
        for pos, tile in original_board.tiles.items()
        if tile == DAMAGED_TRACE
    ]
    while damaged_stack:
        current_damaged_pos = damaged_stack.pop()
        if new_tiles.get(current_damaged_pos) != DAMAGED_TRACE:
            continue
        deduced = _deduced_trace_tile(current_damaged_pos, new_tiles)
        if deduced != DAMAGED_TRACE:
            new_tiles[current_damaged_pos] = deduced
            for neighbor in current_damaged_pos.neighbors():
                damaged_stack.append(neighbor)

    return Mainboard(new_tiles)
