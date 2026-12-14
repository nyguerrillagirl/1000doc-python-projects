# Advent of Code - 2026 - Day 7 - Part1
#
# This approach uses recursion to process the location nodes.
# Note: It does not work for Part 2
#
# Lava Flows
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion



def process_location_instruction(line):
    '''
    We receive a line in the form 'A is at 10606,13707', we want to extract the name: A and put the coordinates
    on the known_locations_dict as { "A" : (10606,13707) }
    :param line:
    :param known_locations_dict:
    :return:
    '''
    parsed_line = line.strip().split(" ")
    location_name = parsed_line[0]
    coordinates = parsed_line[3].strip("()").split(",")
    coordinate_tuple = (int(coordinates[0]), int(coordinates[1]))
    return location_name, coordinate_tuple


def process_between_instruction(line):
    """
    Processes lines similar to: "VVQ is between GKDDP and GBJ"
    :param line:
    :param location_instructions:
    :param dependency_graph:
    :return:
    """
    line_parts = line.strip().split(" ")
    location_name = line_parts[0]
    endpoint1 = line_parts[3]
    endpoint2 = line_parts[5]
    return location_name, endpoint1, endpoint2


def process_offset_instruction(line):
    """
    This functions processes lines in the form: "C is -91,+60 from D"
    :param line:
    :param location_instructions:
    :param dependency_graph:
    :return:
    """
    line_parts = line.strip().split(" ")
    location_name = line_parts[0]
    other_point = line_parts[4]
    coordinate_offset_values = line_parts[2].split(",")
    offset_value = (int(coordinate_offset_values[0]), int(coordinate_offset_values[1]))
    return location_name, offset_value, other_point


def add_to_instruction_dict(location_instructions, location_name, instruction_list_item, dependency_set_item):
    """
    This function handles the fact that a location can be associated with one or more instructions. We add
    the instruction_list_item to the "instruction_list" and the dependency_set_item to the "dependency_list"
    :param location_instructions:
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
        location_instructions[location_name] = {"instruction_list" : [instruction_list_item],
                                  "dependency_list" : [dependency_set_item]}


def build_dependency_graph(location_instructions, points_known_dict):
    """
    This function builds the dependency graph using the location instructions in order to
    get the ordering in which to process the location nodes
    :param location_instructions:
    :param points_known_dict:
    :return:
    """
    dependency_graph_dict = {}
    for key, value in location_instructions.items():
        if key in points_known_dict:
            dependency_graph_dict[key] = set()  # this point must have a location instruction
        else:
            dependency_list = location_instructions[key]["dependency_list"]
            dependency_set = set()
            for set_item in dependency_list:
                dependency_set.update(set_item)
            dependency_graph_dict[key] = dependency_set

    return dependency_graph_dict


def read_and_parse_input(filename):
    '''
    Process the input and create and return three data structures:
    known_locations_dict - holds all points with exact coordinates (no dependencies)
    location_instructions - location_name - location_name and each value is a dictionary with two location_name values: instruction_list
        (usually one) and dependency_list with sets mapping to each instruction.
    dependency_graph - holds the dependency dictionary, where known points are entered as set() and unknown points
        are entered as a set of points they depend on. This will be used to get the list in which nodes
        should be processed
    :param filename: The file name to process
    :return: Three location_name dictionaries: known_locations_dict, location_instructions and dependency_graph
    '''
    # prepare the dictionaries we will use in this exercise
    known_locations_dict = {}
    location_instructions  = {}

    with open(filename, "r") as f:
        for line in f:
            if "is at" in line:
                location_name, location_coordinates = process_location_instruction(line)
                # enter as a known point location
                known_locations_dict[location_name] = location_coordinates
                # add to the location_instructions
                add_to_instruction_dict(location_instructions , location_name, ["location", location_coordinates], set())
            elif "is between" in line:
                location_name, endpoint1, endpoint2 = process_between_instruction(line)
                add_to_instruction_dict(location_instructions , location_name, ["midpoint", endpoint1, endpoint2],
                                        {endpoint1, endpoint2})
            else:
                # assume this is in the form "C is -91,+60 from D"
                location_name, offset_value, other_point = process_offset_instruction(line)
                add_to_instruction_dict(location_instructions , location_name, ["offset", offset_value, other_point ],
                                     {other_point})

    # we build the entire dependency graph here
    dependency_graph = build_dependency_graph(location_instructions , known_locations_dict)
    return known_locations_dict, location_instructions , dependency_graph


def process_offset(coordinate_offset, point_coordinate):
    '''
    This function will process the coordinate_offset_str (e.g. (17, -161)) and apply
    to the point_coordinate (e.g. (10606,13707)) and return the new coordinate value in the form
    (x, y)
    :param coordinate_offset_str:
    :param point_coordinate:
    :return:
    '''
    return coordinate_offset[0] + point_coordinate[0], coordinate_offset[1] + point_coordinate[1]


def process_halfway_between(point_1, point_2):
    return (point_1[0] + point_2[0]) // 2, (point_1[1] + point_2[1]) // 2


def process_endpoint_between(midpoint, endpoint):
    """
    This calculates the "other" endpoint. Given an instruction A is between B and C, which means
    A is the midpoint the coordinates. This handles the case where A and B (or C) is known. We
    can then calculate the "other" endpoint C (or B)
    :param midpoint:
    :param endpoint:
    :return:
    """
    return 2 * midpoint[0] - endpoint[0], 2 * midpoint[1] - endpoint[1]


def calculate_reverse_offset(point, offset):
    """
    This function handles the instruction "C is -91,+60 from D" where we know D we can calculate C!
    :param point:
    :param offset:
    :return:
    """
    p1 = point[0] - offset[0]
    p2 = point[1] - offset[1]
    return p1, p2


def all_dependents_known(dependent_set, known_locations_dict):
    """
    Determines if all locations in the dependent_set are known
    :param dependent_set:
    :return: True if all locations are known, otherwise return False
    """
    for location in dependent_set:
        if location not in known_locations_dict:
            return False

    return True


def evaluate_specific_instruction(target_node, instruction, known_locations_dict):
    if instruction[0] == "offset":
        dependency_point = instruction[2]
        offset_tuple = instruction[1]
        # find offset node in known_locations_dict
        if dependency_point in known_locations_dict:
            # obtain and process
            return process_offset(offset_tuple, known_locations_dict[dependency_point])
        elif target_node in known_locations_dict:
            # do a reverse offset calculation
            return calculate_reverse_offset(known_locations_dict[target_node], offset_tuple)
    elif instruction[0] == "midpoint":
        # ["midpoint", "C", "D"]
        point_1 = instruction[1]
        point_2 = instruction[2]
        # check that both points are in points_knows_dict
        if point_1 in known_locations_dict and point_2 in known_locations_dict:
            return process_halfway_between(known_locations_dict[point_1],
                                                                       known_locations_dict[point_2])
    return None


def evaluate_instruction(target_node, known_locations_dict, location_instructions):
    """
    Given a location we will process all instructions until one returns coordinates (otherwise we send back None)
    We expect this function to be called with the caller knowing that we can process at least one instruction
    :param target_node:
    :param known_locations_dict:
    :param location_instructions:
    :return: coordinates of target_node or None (if not possible).
    """
    instructions = location_instructions[target_node]["instruction_list"]
    print(f"\ttrying to evaluate: {target_node}")
    for index, instruction in enumerate(instructions):
        print(f"\tprocessing instruction: {instruction}")
        # get this instructions's dependent locations
        dependent_set = location_instructions[target_node]["dependency_list"][index]
        # double check that all dependencies are known
        if all_dependents_known(dependent_set, known_locations_dict):
            return evaluate_specific_instruction(target_node, instruction, known_locations_dict)

    print(f"\ttarget_node: {target_node} could not find an instruction to evaluate!!")
    return None


def execute_day07_puzzle_01b(target_node, known_locations_dict, location_instructions, dependency_graph):
    '''
    Processes the dependency graph in order and places the processed points with coordinates into the
    known_locations_dict. We will create a dependency_list from dependency_graph and process each point
    in order and place the resolved point into known_locations_dict

    :param known_locations_dict:
    :param location_instructions:
    :param dependency_graph:
    :return:
    '''
    print(f"Exploring target_node: {target_node}")
    if target_node not in location_instructions:
        # there is not even an instruction for this node
        return None
    if target_node in known_locations_dict:
        print(f"Returning target_node: {target_node} is {known_locations_dict[target_node]}")
        return known_locations_dict[target_node]
    else:
        print(f"We have to find instruction or evaluate dependent locations...")
        # obtain dependents and figure out (call this function recursively)
        dependent_set = dependency_graph[target_node]
        # check if we know enough to evaluate this target_node
        if all_dependents_known(dependent_set, known_locations_dict):
            # go ahead and evaluate
            print(f"for target_node: {target_node} we will evaluate the instruction")
            coordinates = evaluate_instruction(target_node, known_locations_dict, location_instructions)
            known_locations_dict[target_node] = coordinates
            print(f"\t returning coordinates: {coordinates}")
            return coordinates
        else:
            for dependent_location in dependent_set:
                print(f"==> recursion checking location: {dependent_location}")
                dependent_coordinates = \
                    execute_day07_puzzle_01b(dependent_location, known_locations_dict, location_instructions, dependency_graph)
                print(f"\tcompleted {dependent_location} with dependent_coordinates: {dependent_coordinates}")
                known_locations_dict[dependent_location] = dependent_coordinates

            print(f"currently known location: {known_locations_dict}\n")
            target_coordinates = evaluate_instruction(target_node, known_locations_dict, location_instructions)
            known_locations_dict[target_node] = target_coordinates

    if target_node not in known_locations_dict:
        return None
    else:
        return known_locations_dict[target_node]


if __name__ == '__main__':
    # process the input file and populate the location_name data structures
    known_locations_dict, location_instructions, dependency_graph \
        = read_and_parse_input("./data/day_07_puzzle_input_01.txt")
    # try to calculate as many nodes as possible (hopefully SHOVEL is in the mix)
    target_node = "SHOVEL"
    shovel_coordinates = execute_day07_puzzle_01b(target_node, known_locations_dict, location_instructions, dependency_graph)
    print(f"shovel coordinates: {shovel_coordinates}")
