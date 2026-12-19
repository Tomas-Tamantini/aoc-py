from typing import Callable

type MicrowaveButton = Callable[[int], int]


def btn_append(digit: int) -> MicrowaveButton:
    return lambda current_value: current_value * 10 + digit


def btn_multiply(factor: int) -> MicrowaveButton:
    return lambda current_value: current_value * factor


def btn_divide(divisor: int) -> MicrowaveButton:
    return lambda current_value: current_value // divisor


def btn_replace(old_digit: int, new_digit: int) -> MicrowaveButton:
    def replace_digits(current_value: int) -> int:
        if current_value == 0 and old_digit == 0:
            return new_digit
        result = 0
        multiplier = 1
        while current_value > 0:
            digit = current_value % 10
            if digit == old_digit:
                digit = new_digit
            result += digit * multiplier
            multiplier *= 10
            current_value //= 10
        return result

    return replace_digits


def btn_oct() -> MicrowaveButton:
    return lambda current_value: int(oct(current_value)[2:])


def btn_bksp() -> MicrowaveButton:
    return lambda current_value: current_value // 10
