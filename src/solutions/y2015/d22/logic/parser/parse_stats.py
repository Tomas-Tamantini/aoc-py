from src.core.input_reader import InputReader
from src.solutions.shared.parser import parse_key_value_pair
from src.solutions.y2015.d22.logic.parser.boss_stats import BossStats


def _parse_arg_name(arg_name: str) -> str:
    return arg_name.strip().lower().replace(" ", "_")


def parse_boss_stats(input_reader: InputReader) -> BossStats:
    kwargs = {
        _parse_arg_name(key): int(value)
        for key, value in parse_key_value_pair(input_reader).items()
    }
    return BossStats(**kwargs)
