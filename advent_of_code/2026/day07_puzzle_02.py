# Advent of Code - 2026 - Day 7 - Puzzle 2
# Lava Flows
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
from graphlib import TopologicalSorter
from collections import deque

def process_exact_point(line):
    '''
    We receive a line in the form 'A is at 10606,13707', we want to extract the name: A and put the coordinates
    on the points_known_dict as { "A" : (10606,13707) }
    :param line:
    :param points_known_dict:
    :return:
    '''
    parsed_line = line.strip().split(" ")
    return_node = parsed_line[0]
    # extract "(10606,13707)"
    coordinates = parsed_line[3].strip("()").split(",")
    coordinate_tuple = (int(coordinates[0]), int(coordinates[1]))
    return return_node, coordinate_tuple


def process_in_between_point(line):
    """
    Processes lines similar to: "VVQ is between GKDDP and GBJ"
    :param line:
    :param points_unknown_dict:
    :param dependency_dict:
    :return:
    """
    line_parts = line.strip().split(" ")
    point_name = line_parts[0]
    endpoint1 = line_parts[3]
    endpoint2 = line_parts[5]
    return point_name, endpoint1, endpoint2


def process_offset_line(line):
    """
    This functions processes lines in the form: "C is -91,+60 from D"
    :param line:
    :param points_unknown_dict:
    :param dependency_dict:
    :return:
    """
    line_parts = line.strip().split(" ")
    point_name = line_parts[0]
    other_point = line_parts[4]
    coordinate_offset_values = line_parts[2].split(",")
    offset_value = (int(coordinate_offset_values[0]), int(coordinate_offset_values[1]))
    return point_name, offset_value, other_point


def add_name_and_value_to_dependency(point_name, value ):
    """
    This function handles building out the
    :param point_name:
    :param value:
    :return:
    """


def add_to_instruction_dict(instruction_dict, key, instruction_list_item, dependency_set_item):
    if key in instruction_dict:
        # extract entry and extend "instruction_list" and "dependency_list" list items
        instruction_dict[key]["instruction_list"].append(instruction_list_item)
        instruction_dict[key]["dependency_list"].append(dependency_set_item)
    else:
        instruction_dict[key] = { "instruction_list" : [instruction_list_item],
                                  "dependency_list" : [dependency_set_item]}


def build_dependency_graph(instruction_dict, points_known_dict):
    dependency_graph_dict = {}
    for key, value in instruction_dict.items():
        if key in points_known_dict:
            dependency_graph_dict[key] = set()  # this point must have a location instruction
        else:
            dependency_list = instruction_dict[key]["dependency_list"]
            dependency_set = set()
            for set_item in dependency_list:
                dependency_set.update(set_item)
            dependency_graph_dict[key] = dependency_set

    return dependency_graph_dict


def read_and_parse_input(filename):
    '''
    Process the input and create and return three data structures:
    points_known_dict - holds all points with exact coordinates (no dependencies)
    instruction_dict - key - point_name and each value is a dictionary with two key values: instruction_list
        (usually one) and dependency_list with sets mapping to each instruction.
    dependency_graph - holds the dependency dictionary, where known points are entered as set() and unknown points
        are entered as a set of points they depend on
    :param filename:
    :return:
    '''
    # prepare the dictionaries we will use in this exercise
    points_known_dict = {}
    instruction_dict = {}

    with open(filename, "r") as f:
        for line in f:
            if "is at" in line:
                point_name, point_location = process_exact_point(line)
                # enter as a known point
                points_known_dict[point_name] = point_location
                # add to the instruction_dict
                add_to_instruction_dict(instruction_dict, point_name, ["location", point_location], set())
            elif "is between" in line:
                point_name, endpoint1, endpoint2 = process_in_between_point(line)
                add_to_instruction_dict(instruction_dict, point_name, ["between", endpoint1, endpoint2],
                                        {endpoint1, endpoint2})
            else:
                # assume this is in the form "C is -91,+60 from D"
                point_name, offset_value, other_point = process_offset_line(line)
                add_to_instruction_dict(instruction_dict, point_name, ["offset", offset_value, other_point ],
                                     {other_point})

    # we build the entire dependency graph here
    dependency_graph = build_dependency_graph(instruction_dict, points_known_dict)
    return points_known_dict, instruction_dict, dependency_graph


def generate_dependency_list(graph):
    ts = TopologicalSorter(graph)
    return list(ts.static_order())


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
    return 2 * midpoint[0] - endpoint[0], 2 * midpoint[1] - endpoint[1]


def calculate_reverse_offset(point, offset):
    p1 = point[0] - offset[0]
    p2 = point[1] - offset[1]
    return p1, p2


def execute_day07_puzzle_02(points_known_dict, instruction_set_dict, dependency_graph):
    '''
    Processes the dependency graph in order and places the processed points with coordinates into the
    points_known_dict. We will create a dependency_list from dependency_graph and process each point
    in order and place the resolved point into points_known_dict

    :param points_known_dict:
    :param instruction_set_dict:
    :param dependency_graph:
    :return:
    '''
    dependency_list = generate_dependency_list(dependency_graph)
    # process the list in order
    for point_node in dependency_list:
        #print(f"\nprocessing point_node: {point_node}")
        if point_node not in instruction_set_dict:
            continue    # this must be a phantom point - ignore
        # process (if possible) all instructions associated with this node
        instruction_set = instruction_set_dict[point_node]["instruction_list"]
        for instruction in instruction_set:
            # process only "offset" and "between"
            if instruction[0] == "offset":
                dependency_point = instruction[2]
                offset_tuple = instruction[1]
                # find offset node in points_known_dict
                if dependency_point in points_known_dict:
                    # obtain and process
                    points_known_dict[point_node] = process_offset(offset_tuple,points_known_dict[dependency_point])
            elif instruction[0] == "between":
                # ["between", "C", "D"]
                point_1 = instruction[1]
                point_2 = instruction[2]
                # check that both points are in points_knows_dict
                if point_1 in points_known_dict and point_2 in points_known_dict:
                    points_known_dict[point_node] = process_halfway_between(points_known_dict[point_1], points_known_dict[point_2])

    return points_known_dict["SHOVEL"]


def resolve_x(points_known_dict, instruction_dict):
    # we will first see if any of the nodes that are directly or indirectly connected to X can be processed
    queue = deque()
    queue.append("X")
    while queue:
        node_to_process = queue.popleft()
        # process all instructions associated with node_process to see if we can calculate one


if __name__ == '__main__':
    points_known_dict, instruction_dict, dependency_graph = read_and_parse_input("./data/day_07_puzzle_input_01.txt")
    print(f"\ndependency_graph:\n{dependency_graph}")
    target_point = "SHOVEL"
    execute_day07_puzzle_02(points_known_dict,instruction_dict, dependency_graph)
    print(points_known_dict[target_point])
    print(f"X position: {resolve_x(points_known_dict, instruction_dict)})