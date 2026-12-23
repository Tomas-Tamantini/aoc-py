from src.core.io_handler import IOHandler
from src.solutions.y2026.d08.logic.password_generator import (
    anticryptographical_passwords,
)
from src.solutions.y2026.d08.logic.password_params_parser import (
    parse_password_parameters,
)


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 8
    params = parse_password_parameters(io_handler.input_reader(*prob_id))
    generator = anticryptographical_passwords(params.seed)

    result = ""
    index_start = params.password_start - 1
    index_end = index_start + params.password_length
    for password in generator:
        if len(password) >= index_end:
            result = password[index_start:index_end]
            break

    io_handler.write_result(*prob_id, part=1, result=result)
    io_handler.write_result(*prob_id, part=2, result="not implemented")
