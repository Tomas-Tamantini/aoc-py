from typing import Iterator


def _anticryptographical_passwords(seed: str) -> Iterator[str]:
    password = seed
    pointer = 0
    length = 1
    while True:
        yield password
        password += password[pointer : pointer + length][::-1]
        pointer += 1
        length += 1


def anticryptographical_password(
    seed: str, password_start: int, password_length: int
) -> str:
    index_start = password_start - 1
    index_end = index_start + password_length
    for password_p1 in _anticryptographical_passwords(seed):
        if len(password_p1) >= index_end:
            return password_p1[index_start:index_end]
    return ""
