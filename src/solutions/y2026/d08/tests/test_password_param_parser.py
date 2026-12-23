from src.solutions.y2026.d08.logic.password_params_parser import (
    PasswordParameters,
    parse_password_parameters,
)


def test_parse_password_params(input_reader):
    reader = input_reader(
        """
        Seed: abcde
        Password start: 60
        Password length: 8
        """
    )
    params = parse_password_parameters(reader)
    assert params == PasswordParameters(
        seed="abcde", password_start=60, password_length=8
    )
