from day06_puzzle_01 import (
    read_and_parse_input,
    find_corner_nodes,
    find_lowest_connection_node,
    has_only_one_unknown_node,
    execute_day06_puzzle_01,
    are_coordinates_valid,
    find_top_left_node,
    process_grid_row_coordinates,
    find_target_coordinates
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
    grid_connection_dict, middle_cell = execute_day06_puzzle_01(filename)
    print(f"\ngrid_connection_dict: {grid_connection_dict}")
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


def test_009():
    # test the function are_coordinates_valid(provided_coordinate_dict, node_above, new_coordinate) -> bool
    provided_coordinate_dict = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    new_coordinate = (100, 100)
    node_above = 17
    assert are_coordinates_valid(provided_coordinate_dict, node_above, new_coordinate) is True


def test_010():
    # test the function are_coordinates_valid(provided_coordinate_dict, node_above, new_coordinate) -> bool
    provided_coordinate_dict = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    new_coordinate = (0, 22)
    node_above = 2
    assert are_coordinates_valid(provided_coordinate_dict, node_above, new_coordinate) is False


def test_011():
    # make sure we can find top-left node correctly
    filename = '../data/day_06_puzzle_input_test_01.txt'
    grid_connection_dict = {
        7: [-1, 8, 5, -1],
        8: [-1, 3, 6, 7],
        3: [-1, -1, 1, 8],
        5: [7, 6, 2, -1],
        2: [5, 9, -1, -1],
        6: [8, 1, 9, 5],
        1: [3, -1, 4, 6],
        9: [6, 4, -1, 2],
        4: [1, -1, -1, 9]
    }

    provided_coor_dict = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    start_node = 1
    coordinate_dict = { start_node: provided_coor_dict[start_node] }
    top_left_node = find_top_left_node(grid_connection_dict, coordinate_dict, 1, provided_coor_dict, (-1,-1))
    assert top_left_node == 7
    # check that coordinate_dict has node 1, 3, 8, and 7
    assert coordinate_dict[1] == (11,20)
    assert coordinate_dict[3] == (12, 20)
    assert coordinate_dict[8] == (12, 21)
    assert coordinate_dict[7] == (12,22)


def test_012():
    # make sure we can find top-left node correctly
    filename = '../data/day_06_puzzle_input_test_01.txt'
    grid_connection_dict = {
        7: [-1, 8, 5, -1],
        8: [-1, 3, 6, 7],
        3: [-1, -1, 1, 8],
        5: [7, 6, 2, -1],
        2: [5, 9, -1, -1],
        6: [8, 1, 9, 5],
        1: [3, -1, 4, 6],
        9: [6, 4, -1, 2],
        4: [1, -1, -1, 9]
    }

    provided_coor_dict = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    start_node = 1
    coordinate_dict = { start_node: provided_coor_dict[start_node] }
    top_left_node = find_top_left_node(grid_connection_dict, coordinate_dict, 1, provided_coor_dict, (1,1))
    assert top_left_node is None


def test_013():
    # check that we expand the top correctly and place into coordinate_dict correctly
    grid_connection_dict = {
        7: [-1, 8, 5, -1],
        8: [-1, 3, 6, 7],
        3: [-1, -1, 1, 8],
        5: [7, 6, 2, -1],
        2: [5, 9, -1, -1],
        6: [8, 1, 9, 5],
        1: [3, -1, 4, 6],
        9: [6, 4, -1, 2],
        4: [1, -1, -1, 9]
    }

    provided_coor_dict = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    start_node = 1
    coordinate_dict = { start_node: provided_coor_dict[start_node] }
    coordinate_movement = (-1,-1)
    top_left_node = find_top_left_node(grid_connection_dict, coordinate_dict, 1, provided_coor_dict, coordinate_movement)
    assert process_grid_row_coordinates(grid_connection_dict, coordinate_dict, top_left_node, provided_coor_dict,coordinate_movement) is True
    # now check that we add node 8 and 3 to the coordinate_dict
    assert coordinate_dict[8] == (12, 21)
    assert coordinate_dict[3] == (12, 20)


def test_013():
    # check that we expand the top correctly and place into coordinate_dict correctly
    grid_connection_dict = {
        7: [-1, 8, 5, -1],
        8: [-1, 3, 6, 7],
        3: [-1, -1, 1, 8],
        5: [7, 6, 2, -1],
        2: [5, 9, -1, -1],
        6: [8, 1, 9, 5],
        1: [3, -1, 4, 6],
        9: [6, 4, -1, 2],
        4: [1, -1, -1, 9]
    }

    provided_coor_dict = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    start_node = 1
    coordinate_dict = { start_node: provided_coor_dict[start_node] }
    coordinate_movement = (-1,-1)
    top_left_node = find_top_left_node(grid_connection_dict, coordinate_dict, 1, provided_coor_dict, coordinate_movement)
    assert process_grid_row_coordinates(grid_connection_dict, coordinate_dict, top_left_node, provided_coor_dict,(1,1)) is False


# test find_target_coordinates
def test_014():
    # check that we expand the top correctly and place into coordinate_dict correctly
    grid_connection_dict = {
        7: [-1, 8, 5, -1],
        8: [-1, 3, 6, 7],
        3: [-1, -1, 1, 8],
        5: [7, 6, 2, -1],
        2: [5, 9, -1, -1],
        6: [8, 1, 9, 5],
        1: [3, -1, 4, 6],
        9: [6, 4, -1, 2],
        4: [1, -1, -1, 9]
    }

    provided_coor_dict = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    target_node = 7
    assert find_target_coordinates(grid_connection_dict, provided_coor_dict, target_node) == (12,22)


def test_015():
    # check that we expand the top correctly and place into coordinate_dict correctly
    grid_connection_dict = {
        7: [-1, 8, 5, -1],
        8: [-1, 3, 6, 7],
        3: [-1, -1, 1, 8],
        5: [7, 6, 2, -1],
        2: [5, 9, -1, -1],
        6: [8, 1, 9, 5],
        1: [3, -1, 4, 6],
        9: [6, 4, -1, 2],
        4: [1, -1, -1, 9]
    }

    provided_coor_dict = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    target_node = 9
    assert find_target_coordinates(grid_connection_dict, provided_coor_dict, target_node) == (10,21)