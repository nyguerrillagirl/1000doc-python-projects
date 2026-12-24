# Advent of Code - 2026 - Day 7 - Part 2
#
# This version utilizes NumPy linear equation module to solve this puzzle
#
# Lava Flows
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
from collections import deque

# GLOBAL VARIABLES
#  key data structures used throughout
known_locations_dict: dict[str, tuple[int, int]] = {}
location_instructions: dict[str, dict[str, list]] = {}
dependency_graph: dict[str, set] = {}
reverse_dependency_graph: dict[str, set] = {}

# getting data
number_of_instructions: int = 0         # counts number of instructions we process
location_set: set = set()               # collection of all locations that appear

# getting data just on X
X_related_location_set: set = set()
X_instructions: dict[str, dict[str, list]] = {}
X_nodes_without_instructions: set = set()


def process_location_instruction(line: str) -> (str, tuple[int, int]):
    """
    We receive a line in the form 'A is at 10606,13707', we want to extract the location_name: A and put the coordinates
    on the known_locations_dict as { "A" : (10606,13707) }
    :param line:
    :return:
    """
    parsed_line = line.strip().split(" ")
    location_name: str = parsed_line[0]
    coordinates = parsed_line[3].strip("()").split(",")
    coordinate_tuple: tuple[int, int] = (int(coordinates[0]), int(coordinates[1]))
    return location_name, coordinate_tuple


def process_between_instruction(line: str) -> tuple[str, str, str]:
    """
    Processes lines similar to: "VVQ is between GKDDP and GBJ"
    :param line:
    :return:
    """
    line_parts = line.strip().split(" ")
    location_name = line_parts[0]
    endpoint1 = line_parts[3]
    endpoint2 = line_parts[5]
    return location_name, endpoint1, endpoint2


def process_offset_instruction(line: str) -> (str, tuple[int, int], str):
    """
    This functions processes lines in the form: "C is -91,+60 from D"
    :param line:
    :return:
    """
    line_parts = line.strip().split(" ")
    location_name = line_parts[0]
    other_point = line_parts[4]
    coordinate_offset_values = line_parts[2].split(",")
    offset_value = (int(coordinate_offset_values[0]), int(coordinate_offset_values[1]))
    return location_name, offset_value, other_point


def add_to_instruction_dict(location_name: str, instruction_list_item: list, dependency_set_item: set):
    """
    This function handles the fact that a location can be associated with one or more instructions. We add
    the instruction_list_item to the "instruction_list" and the dependency_set_item to the "dependency_list"
    :param location_name:
    :param instruction_list_item:
    :param dependency_set_item:
    :return: an updated location_instructions data structure with the associated location_name updated
    """
    if location_name in location_instructions:
        # extract entry and extend "instruction_list" and "dependency_list" list items
        location_instructions[location_name]["instruction_list"].append(instruction_list_item)
        location_instructions[location_name]["dependency_list"].append(dependency_set_item)
    else:
        location_instructions[location_name] = {"instruction_list": [instruction_list_item],
                                                "dependency_list": [dependency_set_item]}


def build_dependency_graph():
    """
    This function builds the dependency graph using the location instructions in order to
    get the ordering in which to process the location nodes
    :return:
    """
    for key, value in location_instructions.items():
        if key in known_locations_dict:
            dependency_graph[key] = set()  # this point must have a location instruction
        else:
            dependency_list = location_instructions[key]["dependency_list"]
            dependency_set = set()
            for set_item in dependency_list:
                dependency_set.update(set_item)
            dependency_graph[key] = dependency_set


def build_reverse_dependency_graph():
    """
    Since some locations do not have any known instructions they will either be dropped or a reverse offset
    or partial midpoint formula will be used. So this dictionary has a list of locations that depend on it.
    :return:
    """
    global reverse_dependency_graph
    for location_name in location_instructions:
        instruction_list = location_instructions[location_name]["instruction_list"]
        for index, instruction in enumerate(instruction_list):
            dependency_set = location_instructions[location_name]["dependency_list"][index]
            # process each dependent_location
            for dependent_location in dependency_set:
                if dependent_location in reverse_dependency_graph:
                    # add this location_name
                    reverse_dependency_graph[dependent_location].add(location_name)
                else:
                    reverse_dependency_graph[dependent_location] = {location_name}
            if len(dependency_set) == 2:
                items = list(dependency_set)
                # make the two nodes dependent on each other
                reverse_dependency_graph[items[0]].add(items[1])
                reverse_dependency_graph[items[1]].add(items[0])


def track_all_locations():
    """
    This collects all locations inside instructions (on LHS and RHS)
    TODO: Check if this is useful
    :return:
    """
    for location in location_instructions:
        location_set.add(location)
        # process each dependency location set
        dependency_list = location_instructions[location]["dependency_list"]
        for dependency_set in dependency_list:
            location_set.update(dependency_set)


def read_and_parse_input(filename: str):
    """
    Process the input and populate the three key data structures:
    known_locations_dict - holds all points with exact coordinates (no dependencies)
    location_instructions - location_name - location_name and each value is a dictionary with two location_name values:
    instruction_list (usually one) and dependency_list with sets mapping to each instruction.
    dependency_graph - holds the dependency dictionary, where known points are entered as set() and unknown points
        are entered as a set of points they depend on. This will be used to get the list in which nodes
        should be processed
    :param filename: The file name to process
    :return:
    """
    global number_of_instructions
    with open(filename, "r") as f:
        for line in f:
            number_of_instructions += 1
            if "is at" in line:
                location_name, location_coordinates = process_location_instruction(line)
                # enter as a known point location
                known_locations_dict[location_name] = location_coordinates
                # add to the location_instructions
                add_to_instruction_dict(location_name, ["location", location_coordinates], set())
            elif "is between" in line:
                location_name, endpoint1, endpoint2 = process_between_instruction(line)
                add_to_instruction_dict(location_name, ["midpoint", endpoint1, endpoint2],
                                        {endpoint1, endpoint2})
            else:
                # assume this is in the form "C is -91,+60 from D"
                location_name, offset_value, other_point = process_offset_instruction(line)
                add_to_instruction_dict(location_name, ["offset", offset_value, other_point],
                                        {other_point})

    # we build the entire dependency graph here
    build_dependency_graph()
    build_reverse_dependency_graph()
    track_all_locations()

if __name__ == '__main__':
    # process the input file and populate the location_name data structures
    read_and_parse_input("./data/day_07_puzzle_input_01.txt")


