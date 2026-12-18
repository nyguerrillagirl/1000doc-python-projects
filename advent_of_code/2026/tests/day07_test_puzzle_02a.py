# test cases for 2026 day 7 part 2
from day07_puzzle_02a import (
    read_and_parse_input,
    calculate_reverse_offset,
    process_endpoint_between,
    generate_dependency_list,
    add_to_instruction_dict,
    build_dependency_graph,
    process_in_between_point,
    process_offset_line,
    process_exact_point,
    process_offset,
    execute_day07_puzzle_02,
    process_location_node,
    resolve_node_coordinate,
    all_instruction_dependencies_known,
    process_unknown_node,
    extract_instruction_with_node
)

location_instructions = {
    "A" : { "instruction_list" : [["location", (10606, 10606)]],
            "dependency_list" : [set()]
        },
    "B" : { "instruction_list" : [['offset', (17, -161), 'A']],
            "dependency_list" : [{"A"}]
        },
    "C" : { "instruction_list" :[['offset', (-91, 60), 'D']],
            "dependency_list": [{"D"}]
        },
    "E" : { "instruction_list" :[['offset', (10379, 13888), 'D']],
            "dependency_list": [set()]
        },
    "G" : { "instruction_list" :[['offset', (0, 0), 'H']],
            "dependency_list": [{"H"}]
        },
    "SHOVEL" : { "instruction_list" :[['between', 'F', 'C']],
                 "dependency_list": [{"F", "C"}]
            },
    "F": {"instruction_list": [["location", (9960,13817)]],
          "dependency_list": [set()]
          },

    "D" : { "instruction_list" :[['between', 'E', 'B']],
            "dependency_list": [{"E", "B"}]
            }
}

known_locations_dict = {
    "A" : (10606,13707),
    "E": (10379,13888),
    "F": (9960,13817)
}

dependency_graph = {
    "A" : set(),
    "B" : {"A"},
    "C" : {"D"},
    "E" : set(),
    "G" : {"H"},
    "SHOVEL" : {"F", "C"},
    "F" : set(),
    "D" : {"E", "B"}
}

reverse_dependency_graph =  {
    'A': {'B'},
    'D': {'C'},
    'H': {'G'},
    'F': {'SHOVEL'},
    'C': {'SHOVEL'},
    'E': {'D'},
    'B': {'D'}}

def test_001():
    # processing an instruction like "
    SHOVEL = (10185, 13797)
    F = (9960, 13817)
    C = process_endpoint_between(SHOVEL, F)
    assert C == (10410, 13777)


def test_002():
    # processing an instruction like “B is +17,-161 from A”
    # where we know B but not A
    B = (10623,13546)
    offset = (17, -161)
    A = calculate_reverse_offset(B, offset)
    assert A == (10606, 13707)


def test_003():
    # testing adding a new location_name into the  location_instructions
    instruction_dict_test_003 = {}
    key = "A"
    instruction_list_item = ["location", (10606, 10606)]
    dependency_set_item = set()
    add_to_instruction_dict(instruction_dict_test_003, key, instruction_list_item, dependency_set_item)
    assert key in instruction_dict_test_003
    assert instruction_dict_test_003[key]["instruction_list"] == [instruction_list_item]
    assert instruction_dict_test_003[key]["dependency_list"] == [dependency_set_item]


def test_004():
    # testing adding two back-to-back instructions into the location_instructions for the same location_name
    instruction_dict_test_004 = {}
    key = "A"
    instruction_list_item = ["location", (10606, 10606)]
    dependency_set_item = set()
    add_to_instruction_dict(instruction_dict_test_004, key, instruction_list_item, dependency_set_item)
    instruction_list_item2 = ["between", "C", "D"]
    dependency_set_item2 = {"C", "D"}
    add_to_instruction_dict(instruction_dict_test_004, key, instruction_list_item2, dependency_set_item2)
    assert key in instruction_dict_test_004
    assert len(instruction_dict_test_004[key]["instruction_list"]) == 2
    assert len(instruction_dict_test_004[key]["dependency_list"]) == 2
    assert instruction_dict_test_004[key]["instruction_list"][0] == instruction_list_item


def test_004():
    dependency_graph = build_dependency_graph(location_instructions, known_locations_dict)
    assert dependency_graph["A"] == set()
    assert dependency_graph["SHOVEL"] == {"F", "C"}
    assert "H" not in dependency_graph


def test_005():
    line = "D is between E and B"
    point_name, endpoint_1, endpoint_2 = process_in_between_point(line)
    assert point_name == "D"
    assert endpoint_1 == "E"
    assert endpoint_2 == "B"


def test_006():
    instruction_dict_test_006 = {}
    line = "D is between E and B"
    point_name, endpoint_1, endpoint_2 = process_in_between_point(line)
    add_to_instruction_dict(instruction_dict_test_006, point_name, ["between", endpoint_1, endpoint_2], {endpoint_1, endpoint_2})
    assert point_name in instruction_dict_test_006
    assert instruction_dict_test_006[point_name]["instruction_list"][0] == ["between", endpoint_1, endpoint_2]
    assert instruction_dict_test_006[point_name]["dependency_list"][0] == { endpoint_1, endpoint_2}


def test_007():
    line = "C is -91,+60 from D"
    point_name, coordinate_value, other_point = process_offset_line(line)
    assert point_name == "C"
    assert coordinate_value == (-91, 60)
    assert other_point == "D"


def test_008():
    points_known_dict, instruction_dict_test_008, dependency_graph, reverse_dependency_graph \
        = read_and_parse_input("../data/day_07_puzzle_input_test_01.txt")
    assert "A" in points_known_dict
    assert len(instruction_dict_test_008) == 8
    assert instruction_dict_test_008["G"]["instruction_list"][0] == ["offset", (0,0), "H"]
    assert "D" in reverse_dependency_graph
    assert reverse_dependency_graph["D"] == {"C"}


def test_009():
    line = "E is at 10379,13888"
    point_name, coordinates = process_exact_point(line)
    assert point_name == "E"
    assert coordinates == (10379,13888)


def test_010():
    line = "G is +0,-0 from H"
    point_name, coordinate_value, other_point = process_offset_line(line)
    assert point_name == "G"
    assert coordinate_value == (0, 0)
    assert other_point == "H"


def test_011():
    offset_value = (17,-161)
    dependency_point = (10606,13707)
    assert process_offset(offset_value, dependency_point) == (10623,13546)


def test_012():
    points_known_dict, instruction_dict_test_012, dependency_graph, reverse_dependency_graph \
        = read_and_parse_input("../data/day_07_puzzle_input_test_01.txt")
    print(f"\n==>reverse_dependency_graph: {reverse_dependency_graph}")
    # process
    assert execute_day07_puzzle_02(points_known_dict, instruction_dict_test_012, dependency_graph) == (10185,13797)


def test_013():
    # test process_location_node
    node_key = "A"
    # add an extra instruction for "A"
    new_instruction = ["between", "G", "H"]
    location_instructions["A"]["instruction_list"].append(new_instruction)
    location_instructions["A"]["dependency_list"].append({"G", "H"})
    print(f"\n==> instruction_dict: {location_instructions}")
    process_location_node(location_instructions, reverse_dependency_graph, node_key)
    assert "G" in reverse_dependency_graph
    assert reverse_dependency_graph["G"] == {"A"}
    assert "H" in reverse_dependency_graph
    assert reverse_dependency_graph["H"] == {"A"}


def test_014():
    # using resolve_node_coordinates is another way of solving part #1!!!!
    x = "A"
    coordinates = resolve_node_coordinate(known_locations_dict, location_instructions, dependency_graph, reverse_dependency_graph, x)
    assert coordinates == (10606,13707)


def test_015():
    x = "H"
    coordinates = resolve_node_coordinate(known_locations_dict, location_instructions, dependency_graph, reverse_dependency_graph, x)
    assert coordinates is None


def test_016():
    x = "B"
    coordinates = resolve_node_coordinate(known_locations_dict, location_instructions, dependency_graph, reverse_dependency_graph, x)
    assert coordinates == (10623,13546)


def test_017():
    # testing all_instruction_dependencies_known
    assert all_instruction_dependencies_known(known_locations_dict, location_instructions["A"]["dependency_list"][0]) is True


def test_017():
    # testing all_instruction_dependencies_known
    assert all_instruction_dependencies_known(known_locations_dict, location_instructions["D"]["dependency_list"][0]) is False


def test_018():
    # testing process_unknown_node
    assert process_unknown_node("H", known_locations_dict, location_instructions, reverse_dependency_graph) is None


def test_019():
    # testing process_unknown_node
    # make "G" known then "H" should be okay to figure out
    known_locations_dict["G"] = (100, 100)
    assert process_unknown_node("H", known_locations_dict, location_instructions, reverse_dependency_graph) == (100, 100)


def test_020():
    node = "H"
    instruction_node = "G"
    instruction = extract_instruction_with_node(instruction_node, node, location_instructions)
    assert instruction == ['offset', (0, 0), 'H']


def test_020():
    node = "H"
    instruction_node = "G"
    # set up node with more than one instruction
    location_instructions[instruction_node]["instruction_list"].insert(0, ['between', 'A', 'B'])
    location_instructions[instruction_node]["dependency_list"].insert(0, {'A', 'B'})
    instruction = extract_instruction_with_node(instruction_node, node, location_instructions)
    assert instruction == ['offset', (0, 0), 'H']