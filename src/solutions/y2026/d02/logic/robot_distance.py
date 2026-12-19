from functools import lru_cache


@lru_cache(maxsize=None)
def _distance(
    repeating_pattern: str, current_position: int, instruction: str
) -> int:
    next_position = repeating_pattern.index(instruction)
    if next_position > current_position:
        return next_position - current_position
    else:
        return len(repeating_pattern) - current_position + next_position


def robot_distance(repeating_pattern: str, program: str) -> int:
    acc_dist = 0
    current_position = 0
    for instruction in program:
        distance = _distance(repeating_pattern, current_position, instruction)
        acc_dist += distance
        current_position = (current_position + distance) % len(
            repeating_pattern
        )
    return acc_dist


def maximum_distance(repeating_pattern: str, program: str) -> int:
    frequencies = {
        instruction: program.count(instruction) for instruction in set(program)
    }
    acc_dist = 0
    current_position = 0
    while frequencies:
        distances = {
            instruction: _distance(
                repeating_pattern, current_position, instruction
            )
            for instruction in frequencies.keys()
        }
        best_instruction = max(
            distances.keys(), key=lambda instruction: distances[instruction]
        )
        acc_dist += distances[best_instruction] + len(repeating_pattern) * (
            frequencies[best_instruction] - 1
        )
        current_position = repeating_pattern.index(best_instruction)
        del frequencies[best_instruction]

    return acc_dist
