from day06_puzzle_01 import (
    read_and_parse_input,
    find_corner_nodes,
    find_lowest_connection_node,
    has_only_one_unknown_node,
    execute_day06_puzzle_01
)


def test_001():
    filename = '../data/day_06_puzzle_input_test_01.txt'
    resulting_dict = read_and_parse_input(filename)
    print(f"\nresulting_dict: {resulting_dict}")
    assert 7 in resulting_dict
    assert 5 in resulting_dict[7]
    assert 8 in resulting_dict[7]


def test_002():
    filename = '../data/day_06_puzzle_input_test_01.txt'
    resulting_dict = read_and_parse_input(filename)
    corner_node_list = find_corner_nodes(resulting_dict)
    assert 2 in corner_node_list
    assert 3 in corner_node_list
    assert 4 in corner_node_list
    assert 7 in corner_node_list


def test_003():
    # test find_lowest_connection_node
    filename = '../data/day_06_puzzle_input_test_01.txt'
    resulting_dict = read_and_parse_input(filename)
    # add 1 more element to 3
    assert find_lowest_connection_node(resulting_dict, [1, 2, 6]) == 2


# test grid_connection_dict, top_side_nodes on just the top_side processing
def test_004():
    filename = '../data/day_06_puzzle_input_test_01.txt'
    middle_cell = execute_day06_puzzle_01(filename)
    assert middle_cell == 6


def test_005():
    linked_list = [-1, 100, 100, -1]
    assert has_only_one_unknown_node(linked_list) is False


def test_006():
    linked_list = [-1, 100, 0, -1]
    assert has_only_one_unknown_node(linked_list) is True


def test_007():
    linked_list = [-1, 100, 0, 0]
    assert has_only_one_unknown_node(linked_list) is False


def test_008():
    grid_dict = {7: [-1, 8, 5, -1], 8: [-1, 3, 0, 7], 3: [-1, -1, 0, 8], 5: [7, 0, 2, -1], 2: [5, 0, -1, -1]}
    print(f"\nnode 8 : grid_dict[8]: {grid_dict[grid_dict[8][3]][2]}")