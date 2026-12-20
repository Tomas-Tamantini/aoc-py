from src.solutions.y2026.d05.logic.parser import parse_microwave_btns


def test_parse_microwave_btns(input_reader):
    reader = input_reader("[9] [*9] [/2] [1->9] [oct] [bksp]")
    buttons = list(parse_microwave_btns(reader))
    assert buttons[0](123) == 1239
    assert buttons[1](123) == 1107
    assert buttons[2](123) == 61
    assert buttons[3](123) == 923
    assert buttons[4](123) == 173
    assert buttons[5](123) == 12
