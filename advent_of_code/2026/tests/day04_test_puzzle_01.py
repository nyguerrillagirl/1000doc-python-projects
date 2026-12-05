from day04_puzzle_01 import find_unique_colors, construct_barcode_guess, \
    check_for_simple_consistency, find_min_instructions


def test_001():
    barcode = '???'
    unique_color_set = find_unique_colors(barcode)
    assert len(unique_color_set) == 0


def test_002():
    barcode = 'rgbrgbrgbr'
    unique_color_set = find_unique_colors(barcode)
    assert len(unique_color_set) == 3


def test_003():
    barcode = '?rv'
    unique_color_set = find_unique_colors(barcode)
    assert len(unique_color_set) == 2


def test_004():
    barcode = 'o??v???y'
    unique_color_set = find_unique_colors(barcode)
    assert len(unique_color_set) == 3


def test_005():
    barcode = '??b?????'
    unique_color_set = find_unique_colors(barcode)
    assert len(unique_color_set) == 1


def test_006():
    barcode = 'rgbrgbrgbr'
    instructions = 'rgb'
    min_instructions = 3
    assert construct_barcode_guess(instructions, min_instructions, len(barcode)) == 'rgbrgbrgbr'


# check_for_simple_consistency
def test_007():
    barcode = 'o??v???y'
    instruction_barcode_guess = 'o??o??o?'
    assert check_for_simple_consistency(barcode, instruction_barcode_guess) is False


# check_for_simple_consistency
def test_008():
    barcode = 'o??v???y'
    instruction_barcode_guess = 'o??v?o??'
    assert check_for_simple_consistency(barcode, instruction_barcode_guess) is True


def test_009():
    barcode = '??bg?v??'
    instruction_barcode_guess = '?vbg?vbg'
    assert check_for_simple_consistency(barcode, instruction_barcode_guess) is True


def test_010():
    barcode = 'rgbrgbrgbr'
    assert find_min_instructions(barcode) == 3


def test_011():
    barcode = '???'
    assert find_min_instructions(barcode) == 1


def test_012():
    barcode = '?rv'
    assert find_min_instructions(barcode) == 2


def test_013():
    barcode = 'o??v???y'
    assert find_min_instructions(barcode) == 5


def test_013():
    barcode = '??bg?v??'
    assert find_min_instructions(barcode) == 4


def test_014():
    barcode = '??b?????'
    assert find_min_instructions(barcode) == 1

