from src.core.io_handler import IOHandler
from src.solutions.shared.parser.csv_parser import parse_csv


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 1

    reader = io_handler.input_reader(*prob_id)
    numbers = list(parse_csv(reader, mapper=lambda x: int(x[0])))
    sorted_frequencies = sorted((numbers.count(n), n) for n in set(numbers))

    most_common = (
        sorted_frequencies[-1][1]
        * sorted_frequencies[-2][1]
        * sorted_frequencies[-3][1]
    )
    io_handler.write_result(*prob_id, part=1, result=most_common)

    least_common = (
        sorted_frequencies[0][1]
        * sorted_frequencies[1][1]
        * sorted_frequencies[2][1]
    )
    io_handler.write_result(*prob_id, part=2, result=least_common)
