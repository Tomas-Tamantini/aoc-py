import pytest

from src.solutions.y2026.d04.logic.barcode import min_instructions


@pytest.mark.parametrize(
    ("barcode", "expected_min_instructions"),
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ],
)
def test_barcode_instructions(barcode, expected_min_instructions):
    assert min_instructions(barcode) == expected_min_instructions
