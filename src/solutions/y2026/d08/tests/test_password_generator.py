from src.solutions.y2026.d08.logic.password_generator import (
    anticryptographical_passwords,
)


def test_anticryptographical_password_generator():
    generator = anticryptographical_passwords(seed="abcde")
    first_passwords = [next(generator) for _ in range(5)]
    assert first_passwords == [
        "abcde",
        "abcdea",
        "abcdeacb",
        "abcdeacbedc",
        "abcdeacbedccaed",
    ]
