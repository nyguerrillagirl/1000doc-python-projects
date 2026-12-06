from day05_puzzle_01 import (
    read_and_parse_input,
    multiply,
    divide,
    replace_digit,
    dec_2_oct_2_dec,
    backspace,
    append_to_display,
    process_current_button,
    execute_day05_puzzle_01
)


def test_001():
    filename = '../data/day_05_puzzle_input_test_01.txt'
    button_list = read_and_parse_input(filename)
    assert button_list[0] == '9'
    assert button_list[3] == '1->9'
    assert button_list[5] == 'bksp'


def test_002():
    # test multiply
    display = "0"
    button = "*9"
    assert multiply(display, button) == "0"


def test_003():
    # test multiply
    display = "48"
    button = "*2"
    assert multiply(display, button) == "96"


def test_004():
    # test multiply
    display = "118"
    button = "/7"
    result = divide(display, button)
    assert result == "16"
    assert divide(result, button) == "2"


def test_005():
    display = "0"
    button = "0->9"
    result = replace_digit(display, button)
    assert result == "9"


def test_006():
    display = "101"
    button = "1->8"
    result = replace_digit(display, button)
    assert result == "808"


def test_007():
    display = "123"
    button = "oct"
    result = dec_2_oct_2_dec(display)
    assert result == "173"
    assert dec_2_oct_2_dec(result) == "255"


def test_008():
    display = "0"
    button = "bksp"
    assert backspace(display) == "0"


def test_009():
    display = "9"
    button = "bksp"
    assert backspace(display) == "0"


def test_010():
    display = "993"
    button = "bksp"
    assert backspace(display) == "99"


def test_011():
    display = "73"
    button = "bksp"
    assert backspace(display) == "7"


def test_012():
    display = "73"
    button = "8"
    assert append_to_display(display, button) == "738"


def test_012():
    display = "0"
    button = "8"
    assert append_to_display(display, button) == "8"


def test_013():
    display = "0"
    button = ["8"]
    assert process_current_button(display, button) == "8"


def test_013():
    display = "0"
    button = ["9", "oct", "bksp"]
    assert process_current_button(display, button) == "1"


def test_014():
    display = "0"
    button = ["9", "*9", "oct"]
    assert process_current_button(display, button) == "121"


def test_015():
    button_list = read_and_parse_input('../data/day_05_puzzle_input_test_01.txt')
    assert execute_day05_puzzle_01(button_list) == 4268
