from math import prod

from src.core.io_handler import IOHandler
from src.solutions.shared.parser import parse_grid
from src.solutions.y2021.d09.logic.basin import Heightmap


def solve(io_handler: IOHandler) -> None:
    prob_id = 2021, 9

    reader = io_handler.input_reader(*prob_id)

    grid = parse_grid(reader)
    heights = {pos: int(grid.symbol_at(pos)) for pos in grid._pos_to_symbol}
    heightmap = Heightmap(heights)
    basins = list(heightmap.find_basins())

    risk_level_sum = sum(basin.low_point_height + 1 for basin in basins)
    io_handler.write_result(*prob_id, part=1, result=risk_level_sum)

    basin_sizes = sorted((basin.size for basin in basins), reverse=True)
    largest_three_product = prod(basin_sizes[:3])
    io_handler.write_result(*prob_id, part=2, result=largest_three_product)
