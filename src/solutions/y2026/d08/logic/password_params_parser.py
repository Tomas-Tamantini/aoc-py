from src.core.input_reader import InputReader
from src.solutions.shared.parser import parse_key_value_pair


def parse_password_parameters(input_reader: InputReader) -> dict:
    kv = parse_key_value_pair(input_reader)
    return {
        "seed": kv["Seed"],
        "password_start": int(kv["Password start"]),
        "password_length": int(kv["Password length"]),
    }
