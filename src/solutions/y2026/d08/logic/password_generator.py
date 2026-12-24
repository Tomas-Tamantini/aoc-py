from math import floor, sqrt


def _previous_idx(current_idx: int, len_seed: int) -> int:
    delta = current_idx - len_seed - 1
    aux_g = floor((-3 + sqrt(9 + 8 * delta)) / 2)
    aux_t = (aux_g * aux_g + 3 * aux_g) // 2
    return 2 * aux_g + 2 + aux_t - delta


def _password_char_at(index: int, seed: str) -> str:
    if index < len(seed):
        return seed[index]
    previous_idx = _previous_idx(index, len(seed))
    return _password_char_at(previous_idx, seed)


def anticryptographical_password(
    seed: str, password_start: int, password_length: int
) -> str:
    return "".join(
        _password_char_at(idx, seed=seed)
        for idx in range(
            password_start - 1, password_start - 1 + password_length
        )
    )
