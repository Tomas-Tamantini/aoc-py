from typing import Iterator


def anticryptographical_passwords(seed: str) -> Iterator[str]:
    password = seed
    pointer = 0
    length = 1
    while True:
        yield password
        password += password[pointer : pointer + length][::-1]
        pointer += 1
        length += 1
