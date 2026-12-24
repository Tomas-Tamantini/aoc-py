from src.solutions.y2026.d08.logic.password_generator import (
    anticryptographical_password,
)


def test_anticryptographical_password_generator():
    password = anticryptographical_password(
        seed="abcde", password_start=60, password_length=8
    )
    assert password == "dceacbed"
