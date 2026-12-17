from day07_puzzle_01b import (
    execute_day07_puzzle_01b,
    all_dependents_known,
    evaluate_instruction,
    read_and_parse_input
)
import day07_puzzle_01b

day07_puzzle_01b.known_locations_dict = {
    "A" : (10606,13707),
    "E": (10379,13888),
    "F": (9960,13817)
}

day07_puzzle_01b.location_instructions = {
    "A" : { "instruction_list" : [["coordinates", (10606, 10606)]],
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
    "SHOVEL" : { "instruction_list" :[['midpoint', 'F', 'C']],
                 "dependency_list": [{"F", "C"}]
            },
    "F": {"instruction_list": [["coordinates", (9960,13817)]],
          "dependency_list": [set()]
          },

    "D" : { "instruction_list" :[['midpoint', 'E', 'B']],
            "dependency_list": [{"E", "B"}]
            }
}

day07_puzzle_01b.dependency_graph = {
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
    # test all_dependents_known (failure)
    day07_puzzle_01b.known_locations_dict = {
        "A": (10606, 13707),
        "E": (10379, 13888),
        "F": (9960, 13817)
    }

    assert day07_puzzle_01b.all_dependents_known({"D"}) is False
    assert day07_puzzle_01b.all_dependents_known({"A", "D"}) is False
    assert day07_puzzle_01b.all_dependents_known({"A", "F"}) is True


def test_004():
    # test evaluate_instruction(location_node, known_locations_dict, location_instructions)
    known_locations_dict = {
        "A": (10606, 13707),
        "E": (10379, 13888),
        "F": (9960, 13817)
    }
    target_node = "B"
    assert evaluate_instruction(target_node) == (10623,13546)


def test_005():
    # test the example file
    # try to calculate as many nodes as possible (hopefully SHOVEL is in the mix)
    target_node = "SHOVEL"
    shovel_coordinates = execute_day07_puzzle_01b(target_node)
    assert shovel_coordinates == (10185,13797)
