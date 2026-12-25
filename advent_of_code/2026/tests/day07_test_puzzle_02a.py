# test cases for 2026 day 7 part 2
from day07_puzzle_02a import (
    read_and_parse_input,
    calculate_reverse_offset,
    process_endpoint_between,
    add_to_instruction_dict,
    build_dependency_graph,
    track_all_locations,
    build_reverse_dependency_graph,
    has_one_unknown_dependent
)
import day07_puzzle_02a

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
    day07_puzzle_02a.location_instructions = location_instructions
    day07_puzzle_02a.known_locations_dict = known_locations_dict
    day07_puzzle_02a.dependency_graph = dependency_graph
    track_all_locations()
    assert len(day07_puzzle_02a.location_set) == 9


def test_002():
    # test build_reverse_dependency_graph
    day07_puzzle_02a.location_instructions = location_instructions
    day07_puzzle_02a.known_locations_dict = known_locations_dict
    day07_puzzle_02a.dependency_graph = dependency_graph
    day07_puzzle_02a.reverse_dependency_graph = {}
    build_reverse_dependency_graph()
    assert "B" in day07_puzzle_02a.reverse_dependency_graph["A"]
    assert "G" in day07_puzzle_02a.reverse_dependency_graph["H"]
    assert "E" in day07_puzzle_02a.reverse_dependency_graph["B"]
    #print(f"\n==> reverse_dependency_graph['E'] = {day07_puzzle_02a.reverse_dependency_graph['E']}")


def test_003():
    # test has_one_unknown_dependent
    day07_puzzle_02a.known_locations_dict = known_locations_dict
    test_set = {"A"}
    assert has_one_unknown_dependent(test_set) is False


def test_004():
    # test has_one_unknown_dependent
    day07_puzzle_02a.known_locations_dict = known_locations_dict
    test_set = {"A", "G"}
    assert has_one_unknown_dependent(test_set) is True


def test_005():
    # test has_one_unknown_dependent
    day07_puzzle_02a.known_locations_dict = known_locations_dict
    test_set = {"A", "G", "Z"}
    assert has_one_unknown_dependent(test_set) is False