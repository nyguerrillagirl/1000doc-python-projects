from day03_puzzle_02 import read_and_process_input, execute_day03_puzzle_02


def test_001():
    test_file = '../data/day_03_puzzle_input_test_01.txt'
    points, row_dict, col_dict = read_and_process_input(test_file)
    assert row_dict[0] == [0,4]
    assert 1 not in row_dict
    assert row_dict[4] == [0,4]
    assert col_dict[0] == [0,4]
    assert 1 not in col_dict
    assert col_dict[4] == [0,4]
    assert len(points) == 4


def test_002():
    test_file = '../data/day_03_puzzle_input_test_01.txt'
    assert execute_day03_puzzle_02(test_file) == 1


def test_003():
    test_file = '../data/day_03_puzzle_input_test_05.txt'
    assert execute_day03_puzzle_02(test_file) == 1


def test_004():
    test_file = '../data/day_03_puzzle_input_test_06.txt'
    assert execute_day03_puzzle_02(test_file) == 1

def test_005():
    test_file = '../data/day_03_puzzle_input_test_07.txt'
    assert execute_day03_puzzle_02(test_file) == 6
