from enum import Enum, auto

from src.solutions.shared.geometry import Direction


class Trace(Enum):
    CONNECTED = auto()
    DISCONNECTED = auto()
    UNKNOWN = auto()


type MainboardTile = dict[Direction, Trace]

UR_TRACE = {
    Direction.UP: Trace.CONNECTED,
    Direction.RIGHT: Trace.CONNECTED,
    Direction.DOWN: Trace.DISCONNECTED,
    Direction.LEFT: Trace.DISCONNECTED,
}

UD_TRACE = {
    Direction.UP: Trace.CONNECTED,
    Direction.RIGHT: Trace.DISCONNECTED,
    Direction.DOWN: Trace.CONNECTED,
    Direction.LEFT: Trace.DISCONNECTED,
}

UL_TRACE = {
    Direction.UP: Trace.CONNECTED,
    Direction.RIGHT: Trace.DISCONNECTED,
    Direction.DOWN: Trace.DISCONNECTED,
    Direction.LEFT: Trace.CONNECTED,
}

RD_TRACE = {
    Direction.UP: Trace.DISCONNECTED,
    Direction.RIGHT: Trace.CONNECTED,
    Direction.DOWN: Trace.CONNECTED,
    Direction.LEFT: Trace.DISCONNECTED,
}

RL_TRACE = {
    Direction.UP: Trace.DISCONNECTED,
    Direction.RIGHT: Trace.CONNECTED,
    Direction.DOWN: Trace.DISCONNECTED,
    Direction.LEFT: Trace.CONNECTED,
}

DL_TRACE = {
    Direction.UP: Trace.DISCONNECTED,
    Direction.RIGHT: Trace.DISCONNECTED,
    Direction.DOWN: Trace.CONNECTED,
    Direction.LEFT: Trace.CONNECTED,
}

OBSTRUCTION = {
    Direction.UP: Trace.DISCONNECTED,
    Direction.RIGHT: Trace.DISCONNECTED,
    Direction.DOWN: Trace.DISCONNECTED,
    Direction.LEFT: Trace.DISCONNECTED,
}

DAMAGED_TRACE = {
    Direction.UP: Trace.UNKNOWN,
    Direction.RIGHT: Trace.UNKNOWN,
    Direction.DOWN: Trace.UNKNOWN,
    Direction.LEFT: Trace.UNKNOWN,
}
