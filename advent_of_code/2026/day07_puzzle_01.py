# Advent of Code - 2026 - Day 7 - Puzzle 1
# Lava Flows
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
from graphlib import TopologicalSorter


def process_exact_point(line, points_known_dict):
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
    points_known_dict[return_node] = (int(coordinates[0]), int(coordinates[1]))
    return return_node


def process_in_between_point(line, points_unknown_dict, dependency_dict):
    """
    Processes lines similar to: "VVQ is between GKDDP and GBJ"
    :param line:
    :param points_unknown_dict:
    :param dependency_dict:
    :return:
    """
    line_parts = line.strip().split(" ")
    dependent_node = line_parts[0]
    point1 = line_parts[3]
    point2 = line_parts[5]
    points_unknown_dict[dependent_node] = ['between', point1, point2]
    dependency_dict[dependent_node] = {point1, point2}


def process_offset_line(line, points_unknown_dict, dependency_dict):
    """
    This functions processes lines in the form: "C is -91,+60 from D"
    :param line:
    :param points_unknown_dict:
    :param dependency_dict:
    :return:
    """
    line_parts = line.strip().split(" ")
    node = line_parts[0]
    dependent_node = line_parts[4]
    coordinate_offset = '(' + line_parts[2] + ')'
    # add to dictionaries
    points_unknown_dict[node] = ['offset', coordinate_offset, dependent_node]
    dependency_dict[node] = {dependent_node}

def read_and_parse_input(filename):
    '''
    Process the input and create and return three data structures:
    points_known_dict - holds all points with exact coordinates (no dependencies)
    points_unknown_dict - holds all points that have a dependency (even squirrely ones)
    dependency_dict - holds the dependency dictionary, where known points are entered as set() and unknown points
        are entered as a set of points they depend on
    :param filename:
    :return:
    '''
    # prepare the dictionaries we will use in this exercise
    points_known_dict = {}
    points_unknown_dict = {}
    dependency_dict = {}

    with open(filename, "r") as f:
        for line in f:
            if "is at" in line:
                point_name = process_exact_point(line, points_known_dict)
                dependency_dict[point_name] = set()
            elif "is between" in line:
                process_in_between_point(line, points_unknown_dict, dependency_dict )
            else:
                # assume this is in the form "C is -91,+60 from D"
                process_offset_line(line, points_unknown_dict, dependency_dict)

    return points_known_dict, points_unknown_dict, dependency_dict

def generate_dependency_list(graph):
    ts = TopologicalSorter(graph)
    return list(ts.static_order())


def process_offset(coordinate_offset_str, point_coordinate):
    '''
    This function will process the coordinate_offset_str (e.g. '(+17, -161)') and apply
    to the point_coordinate (e.g. (10606,13707)) and return the new coordinate value in the form
    (x, y)
    :param coordinate_offset_str:
    :param point_coordinate:
    :return:
    '''
    x, y = coordinate_offset_str.strip("()").split(",")
    point = (int(x), int(y))
    return point[0] + point_coordinate[0], point[1] + point_coordinate[1]


def process_halfway_between(point_1, point_2):
    return (point_1[0] + point_2[0]) // 2, (point_1[1] + point_2[1]) // 2


def execute_day07_puzzle_01(points_known_dict, points_unknown_dict, dependency_dict):
    '''
    Processes the dependency dict in order and places the processed points with coordinates into the
    points_knows_dict. We will create a dependency graph from dependency_dict and process each point
    in order and place the resolved point into points_known_dict

    :param points_known_dict:
    :param points_unknown_dict:
    :param dependency_dict:
    :return:
    '''
    dependency_list = generate_dependency_list(dependency_dict)
    # process the list in order
    for point_node in dependency_list:
        #print(f"\nprocessing point_node: {point_node}")
        if point_node in points_known_dict:
            #print(f"\npoint_node is already processed. coordinates: {points_known_dict[point_node]}")
            continue
        else:
            # we should be able to find the one or two points this point depends on
            if point_node not in points_unknown_dict:
                #print(f"\npoint_node is a phantom - skip")
                continue    # this must be a phantom point - ignore
            instruction = points_unknown_dict[point_node]
            #print(f"\ninstructions: {instruction}")
            if instruction[0] == "offset":
                #print(f"\n\tprocessing offset...")
                dependency_point = instruction[2]
                #print(f"\nsearching for dependency point {dependency_point} in known point list")
                # find offset node in points_known_dict
                if dependency_point in points_known_dict:
                    # obtain and process
                    points_known_dict[point_node] = process_offset(instruction[1],points_known_dict[dependency_point])
                    #print(f"\njust added coordinate: {points_known_dict[point_node]} for point_node: {point_node}")
                # else:
                #     # this must be a don't care or don't need dependency point
                #     points_known_dict[point_node] = (None, None)
            elif instruction[0] == "between":
                #print(f"\n\tprocessing between...")
                point_1 = instruction[1]
                point_2 = instruction[2]
                # check that both points are in points_knows_dict
                if point_1 in points_known_dict and point_2 in points_known_dict:
                    points_known_dict[point_node] = process_halfway_between(points_known_dict[point_1], points_known_dict[point_2])
                    #print(f"\npoint_1: {points_known_dict[point_1]}, point_2: {points_known_dict[point_2]} result: {points_known_dict[point_node]}")

    return points_known_dict["SHOVEL"]


if __name__ == '__main__':
    points_known_dict, points_unknown_dict, dependency_dict = read_and_parse_input("./data/day_07_puzzle_input_01.txt")
    target_point = "SHOVEL"
    execute_day07_puzzle_01(points_known_dict,points_unknown_dict, dependency_dict)
    print(points_known_dict[target_point])