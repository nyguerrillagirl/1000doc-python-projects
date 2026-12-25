# Advent of Code - 2026 - Day 7 - Part 2
#
# This is the 'tough' way of approaching this puzzle.  We will try to "solve"
# the equations by discovering the places we get stuck and coming with code
# to resolve it.
# Note: It does not work for Part 2
#
# Lava Flows
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
from collections import deque
from day07_generate_sympy_data import generate_symbols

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
                    reverse_dependency_graph[dependent_location] = { location_name }
            if len(dependency_set) == 2:
                items = list(dependency_set)
                # make the two nodes dependent on each other
                reverse_dependency_graph[items[0]].add(items[1])
                reverse_dependency_graph[items[1]].add(items[0])
    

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


def process_offset(coordinate_offset: tuple[int, int], point_coordinate: tuple[int, int]) -> tuple[int, int]:
    """
    This function will process the coordinate_offset_str (e.g. (17, -161)) and apply
    to the point_coordinate (e.g. (10606,13707)) and return the new coordinate value in the form
    (x, y)
    :param coordinate_offset:
    :param point_coordinate:
    :return:
    """
    return coordinate_offset[0] + point_coordinate[0], coordinate_offset[1] + point_coordinate[1]


def process_halfway_between(point_1: tuple[int, int], point_2: tuple[int, int]) -> tuple[int, int]:
    return (point_1[0] + point_2[0]) // 2, (point_1[1] + point_2[1]) // 2


def process_endpoint_between(midpoint: tuple[int, int], endpoint: tuple[int, int]) -> tuple[int, int]:
    """
    This calculates the "other" endpoint. Given an instruction A is between B and C, which means
    A is the midpoint the coordinates. This handles the case where A and B (or C) is known. We
    can then calculate the "other" endpoint C (or B)
    :param midpoint:
    :param endpoint:
    :return:
    """
    return 2 * midpoint[0] - endpoint[0], 2 * midpoint[1] - endpoint[1]


def calculate_reverse_offset(point: tuple[int, int], offset: tuple[int, int]) -> tuple[int, int]:
    """
    This function handles the instruction "C is -91,+60 from D" where we know D we can calculate C!
    :param point:
    :param offset:
    :return:
    """
    p1 = point[0] - offset[0]
    p2 = point[1] - offset[1]
    return p1, p2


def all_dependents_known(dependent_set: set[str]) -> bool:
    """
    Determines if all locations in the dependent_set are known
    :param dependent_set:
    :return: True if all locations are known, otherwise return False
    """
    for location in dependent_set:
        if location not in known_locations_dict:
            return False

    return True


def evaluate_specific_instruction(location_node: str, instruction: list) -> tuple[int, int] | None:
    if instruction[0] == "offset":
        dependency_point = instruction[2]
        offset_tuple = instruction[1]
        # find offset node in known_locations_dict
        if dependency_point in known_locations_dict:
            # obtain and process
            return process_offset(offset_tuple, known_locations_dict[dependency_point])
        elif location_node in known_locations_dict:
            # do a reverse offset calculation
            return calculate_reverse_offset(known_locations_dict[location_node], offset_tuple)
    elif instruction[0] == "midpoint":
        # ["midpoint", "C", "D"]
        point_1 = instruction[1]
        point_2 = instruction[2]
        # check that both points are in points_knows_dict
        if point_1 in known_locations_dict and point_2 in known_locations_dict:
            return process_halfway_between(known_locations_dict[point_1],
                                           known_locations_dict[point_2])
    return None


def evaluate_instruction(location_node: str) -> tuple[int, int] | None:
    """
    Given a location we will process all instructions until one returns coordinates (otherwise we send back None)
    We expect this function to be called with the caller knowing that we can process at least one instruction
    :param location_node:
    :return: coordinates of location_node or None (if not possible).
    """
    instructions = location_instructions[location_node]["instruction_list"]
    for index, instruction in enumerate(instructions):
        # get this instructions dependent locations
        dependent_set = location_instructions[location_node]["dependency_list"][index]
        # double check that all dependencies are known
        if all_dependents_known(dependent_set):
            return evaluate_specific_instruction(location_node, instruction)

    return None


def execute_day07_puzzle_01b(target_location_node: str) -> tuple[int, int] | None:
    """
    Processes the dependency graph in order and places the processed points with coordinates into the
    known_locations_dict. We will create a dependency_list from dependency_graph and process each point
    in order and place the resolved point into known_locations_dict
    :param: location_node holds the location coordinates we need to evaluate
    :return: if successful return known_locations_dict[location_node], otherwise return None
    """
    if target_location_node not in location_instructions:
        # there is not even an instruction for this node
        return None
    if target_location_node in known_locations_dict:
        # we already know the coordinates for this node
        return known_locations_dict[target_location_node]
    else:
        # obtain dependents and figure out (call this function recursively)
        dependent_set = dependency_graph[target_location_node]
        # check if we know enough to evaluate this location_node
        if all_dependents_known(dependent_set):
            # go ahead and evaluate
            coordinates = evaluate_instruction(target_location_node)
            known_locations_dict[target_location_node] = coordinates
            return coordinates
        else:
            for dependent_location in dependent_set:
                dependent_coordinates = \
                    execute_day07_puzzle_01b(dependent_location)
                known_locations_dict[dependent_location] = dependent_coordinates

            target_coordinates = evaluate_instruction(target_location_node)
            known_locations_dict[target_location_node] = target_coordinates

    if target_location_node not in known_locations_dict:
        return None
    else:
        return known_locations_dict[target_location_node]


def track_all_locations():
    for location in location_instructions:
        location_set.add(location)
        # process each dependency location set
        dependency_list = location_instructions[location]["dependency_list"]
        for dependency_set in dependency_list:
            location_set.update(dependency_set)


def process_x_data():
    """
    This is an informational-only function to obtain interesting data on location X.
    :return:
    """
    global X_related_location_set
    global X_instructions
    global X_nodes_without_instructions
    queue = deque()
    queue.append("X")
    while queue:
        # pop the first node
        location_node = queue.popleft()
        # add to the set of nodes we processed (so we don't re-visit)
        X_related_location_set.add(location_node)
        # Process all instructions and dependencies
        if location_node in location_instructions:
            # move this X-related instruction into the X_instructions dictionary
            X_instructions[location_node] = location_instructions[location_node]
            # get the list of instructions associated with this location_node
            instruction_list = location_instructions[location_node]["instruction_list"]
            for index, instruction in enumerate(instruction_list):
                # find all dependencies of this node and place on queue
                instruction_dependency_set = location_instructions[location_node]["dependency_list"][index]
                for dependent_node in instruction_dependency_set:
                    # only queue up nodes not seen yet
                    if dependent_node not in X_related_location_set:
                        queue.append(dependent_node)
        else:
            X_nodes_without_instructions.add(location_node)
        # Process all reverse_dependency_graph locations for this location_node
        if location_node in reverse_dependency_graph:
            reverse_set = reverse_dependency_graph[location_node]
            for reverse_dependency_location in reverse_set:
                if reverse_dependency_location not in X_related_location_set:
                    # only queue up nodes not seen yet
                    queue.append(reverse_dependency_location)


def has_one_unknown_dependent(instruction_dependency_set: set) -> bool:
    count = 0
    for dependent_location in instruction_dependency_set:
        if dependent_location not in known_locations_dict:
            count += 1
    return count == 1


def figure_out_all_X_locations():
    """
    Using the X related data structures try to figure out as many of the locations associated
    with X as possible until no more can be found.
    :return:
    """
    global X_related_location_set
    global X_instructions
    global X_nodes_without_instructions
    found_one = True
    while found_one:
        found_one = False   # if a new location value is found then set to True so we can do this one more time
        for location in X_related_location_set:
            if location in known_locations_dict:
                # check if the location has any instructions with unknown dependent locations
                instruction_list = X_instructions[location]["instruction_list"]
                for index, instruction in enumerate(instruction_list):
                    if has_one_unknown_dependent(X_instructions[location]["dependency_list"][index]):
                        pass
            else:
                # see if we can solve it now
                coordinates = evaluate_instruction(location)
                if coordinates:
                    known_locations_dict[location] = coordinates
                    found_one = True




def find_known_x_locations():
    global X_related_location_set
    count = 0
    for location in X_related_location_set:
        if location in known_locations_dict:
            count += 1
    return count


if __name__ == '__main__':
    # process the input file and populate the location_name data structures
    read_and_parse_input("./data/day_07_puzzle_input_01.txt")
    track_all_locations()
    # print relevant data
    print(f"total number of locations: {len(location_set)}")
    print(f"total number of instructions: {number_of_instructions}")
    print(f"total number of known_locations (at start of processing): {len(known_locations_dict)}")
    process_x_data()
    print(f"number of locations associated with X: {len(X_related_location_set)}")
    print(f"\tlocations: {X_related_location_set}")
    print(f"number of instructions associated with X: {len(X_instructions)}")
    print(f"\tinstructions: {X_instructions}")
    print(f"number of location nodes with no instructions: {len(X_nodes_without_instructions)}")
    # find out how many location in X_related_location_set are known
    print(f"BEFORE known x locations: {find_known_x_locations()}")
    figure_out_all_X_locations()
    print(f"AFTER known x locations: {find_known_x_locations()}")


