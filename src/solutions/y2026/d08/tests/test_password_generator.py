from src.solutions.y2026.d08.logic.password_generator import (
    anticryptographical_password,
)


def test_anticryptographical_password_generator():
    password = anticryptographical_password(
        seed="abcde", password_start=60, password_length=8
    )
    assert password == "dceacbed"


def test_anticryptographical_password_generator_runs_efficiently():
    password = anticryptographical_password(
        seed="abcde", password_start=100000000000060, password_length=8
    )
    assert password == "edebcaac"
