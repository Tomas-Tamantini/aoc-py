from src.core.io_handler import IOHandler
from src.solutions.y2026.d08.logic.password_generator import (
    anticryptographical_password,
)
from src.solutions.y2026.d08.logic.password_params_parser import (
    parse_password_parameters,
)


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 8
    params = parse_password_parameters(io_handler.input_reader(*prob_id))

    password_p1 = anticryptographical_password(**params)
    io_handler.write_result(*prob_id, part=1, result=password_p1)

    password_p2 = anticryptographical_password(
        seed=params["seed"],
        password_start=params["password_start"] + 100000000000000,
        password_length=params["password_length"],
    )
    io_handler.write_result(*prob_id, part=2, result=password_p2)
