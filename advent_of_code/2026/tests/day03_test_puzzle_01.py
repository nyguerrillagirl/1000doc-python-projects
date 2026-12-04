from day03_puzzle_01 import read_and_process_input, do_points_exist, execute_day03_puzzle_01

def test_001():
    test_file = '../data/day_03_puzzle_input_test_01.txt'
    row_dict, col_dict, max_row, max_col = read_and_process_input(test_file)
    assert row_dict[0] == [0,4]
    assert 1 not in row_dict
    assert row_dict[4] == [0,4]
    assert col_dict[0] == [0,4]
    assert 1 not in col_dict
    assert col_dict[4] == [0,4]
    assert max_row == 4
    assert max_col == 4


def test_002():
    test_file = '../data/day_03_puzzle_input_test_02.txt'
    row_dict, col_dict, max_row, max_col = read_and_process_input(test_file)
    assert row_dict[0] == [0, 2, 3, 4]
    assert col_dict[4] == [0, 1, 2, 4]
    assert max_row == 4
    assert max_col == 4


def test_003():
    test_file = '../data/day_03_puzzle_input_test_03.txt'
    row_dict, col_dict, max_row, max_col = read_and_process_input(test_file)
    assert row_dict[4] == [0,4]
    assert col_dict[2] == [2,6]
    assert max_row == 6
    assert max_col == 6


def test_004():
    test_file = '../data/day_03_puzzle_input_test_01.txt'
    row_dict, col_dict, max_row, max_col = read_and_process_input(test_file)

    bottom_left = (0,4)
    bottom_right = (4,4)

    assert do_points_exist(col_dict, bottom_left, bottom_right)


def test_005():
    test_file = '../data/day_03_puzzle_input_test_01.txt'
    row_dict, col_dict, max_row, max_col = read_and_process_input(test_file)

    bottom_left = (0, 3)
    bottom_right = (4, 3)

    assert do_points_exist(col_dict, bottom_left, bottom_right) is False


def test_006():
    test_file = '../data/day_03_puzzle_input_test_01.txt'
    row_dict, col_dict, max_row, max_col = read_and_process_input(test_file)

    bottom_left = (1, 3)
    bottom_right = (4, 0)

    assert do_points_exist(col_dict, bottom_left, bottom_right) is False


def test_007():
    test_file = '../data/day_03_puzzle_input_test_01.txt'
    assert 1 == execute_day03_puzzle_01(test_file)


def test_008():
    test_file = '../data/day_03_puzzle_input_test_02.txt'
    assert 1 == execute_day03_puzzle_01(test_file)


def test_009():
    test_file = '../data/day_03_puzzle_input_test_03.txt'
    assert 2 == execute_day03_puzzle_01(test_file)


def test_010():
    test_file = '../data/day_03_puzzle_input_test_04.txt'
    assert 30 == execute_day03_puzzle_01(test_file)