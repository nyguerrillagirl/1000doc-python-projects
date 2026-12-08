from day07_puzzle_01 import (
    read_and_parse_input,
    execute_day07_puzzle_01,
    generate_dependency_list,
    process_offset,
    process_halfway_between,
    process_exact_point,
    process_in_between_point,
    process_offset_line
)

points_known_dict = {
    "A" : (10606,13707),
    "E": (10379,13888),
    "F": (9960,13817)
}
points_unknown_dict = {
    "B" : ['offset', '(+17, -161)', 'A'],
    "C" : ['offset', '(-91, +60)', 'D'],
    "G" : ['offset', '(+0, -0)', 'H'],
    "SHOVEL" : ['between', 'F', 'C'],
    "D" : ['between', 'E', 'B']
}
dependency_dict = {
    "A" : set(),
    "B" : {"A"},
    "C" : {"D"},
    "E" : set(),
    "G" : {"H"},
    "SHOVEL" : {"F", "C"},
    "F" : set(),
    "D" : {"E", "B"}
}


def test_001():
    # hardcode required data structures and see if correct value is returned
    dependency_list = generate_dependency_list(dependency_dict)
    print(f"\ndependency_list: {dependency_list}")


def test_002():
    # test that we can generate the correct offset
    b_offset = '(+17, -161)'
    dependency_point_a = (10606,13707)
    assert process_offset(b_offset, dependency_point_a) == (10623, 13546)


def test_003():
    # process_halfway_between
    point_1 = (10379, 13888)
    point_2 = (10623, 13546)

    assert process_halfway_between(point_1, point_2) == (10501, 13717)


def test_004():
    f = (9960, 13817)
    c = (10410,13777)
    assert process_halfway_between(f, c) == (10185,13797)


def test_005():
    assert execute_day07_puzzle_01(points_known_dict, points_unknown_dict, dependency_dict) == (10185,13797)


def test_006():
    # testing line: A is at 10606,13707
    line = "A is at 10606,13707"
    points_known_dict_test_006 = {}
    assert process_exact_point(line,points_known_dict_test_006) == "A"
    assert points_known_dict_test_006["A"] == (10606,13707)


def test_007():
    line = "VVQ is between GKDDP and GBJ"
    points_unknown_dict_test_007 = {}
    dependency_dict_test_007 = {}
    process_in_between_point(line, points_unknown_dict_test_007, dependency_dict_test_007)
    assert points_unknown_dict_test_007["VVQ"] == ['between', 'GKDDP', 'GBJ']
    assert dependency_dict_test_007["VVQ"] == {'GKDDP', 'GBJ'}


def test_008():
    line = "C is -91,+60 from D"
    points_unknown_dict_test_008 = {}
    dependency_dict_test_008 = {}
    process_offset_line(line, points_unknown_dict_test_008,dependency_dict_test_008)
    assert points_unknown_dict_test_008["C"] == ["offset", "(-91,+60)", "D"]
    assert dependency_dict_test_008["C"] == {"D"}


def test_009():
    points_known_dict_009, points_unknown_dict_009, dependency_dict_009 \
        = read_and_parse_input("../data/day_07_puzzle_input_test_01.txt")
    target_point = "SHOVEL"
    execute_day07_puzzle_01(points_known_dict_009,points_unknown_dict_009, dependency_dict_009)
    assert points_known_dict_009["SHOVEL"] == (10185,13797)
