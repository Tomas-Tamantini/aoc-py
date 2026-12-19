from src.core.io_handler import IOHandler
from src.solutions.y2026.d04.logic.barcode import min_instructions


def solve(io_handler: IOHandler) -> None:
    prob_id = 2026, 4

    barcodes = list(io_handler.input_reader(*prob_id).read_stripped_lines())

    sum_instructions = sum(min_instructions(barcode) for barcode in barcodes)
    io_handler.write_result(*prob_id, part=1, result=sum_instructions)

    single_barcode = "".join(barcodes)
    single_barcode_instructions = min_instructions(single_barcode)
    io_handler.write_result(
        *prob_id, part=2, result=single_barcode_instructions
    )
