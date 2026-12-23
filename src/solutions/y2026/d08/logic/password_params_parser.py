from dataclasses import dataclass

from src.core.input_reader import InputReader
from src.solutions.shared.parser import parse_key_value_pair


@dataclass(frozen=True)
class PasswordParameters:
    seed: str
    password_start: int
    password_length: int


def parse_password_parameters(
    input_reader: InputReader,
) -> PasswordParameters:
    kv = parse_key_value_pair(input_reader)
    return PasswordParameters(
        seed=kv["Seed"],
        password_start=int(kv["Password start"]),
        password_length=int(kv["Password length"]),
    )
