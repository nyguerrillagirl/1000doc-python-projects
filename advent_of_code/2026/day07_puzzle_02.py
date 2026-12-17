# Advent of Code - 2026 - Day 7 - Puzzle 2
# Lava Flows
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
from graphlib import TopologicalSorter
from collections import deque

def process_exact_point(line):
    '''
    We receive a line in the form 'A is at 10606,13707', we want to extract the name: A and put the coordinates
    on the known_locations_dict as { "A" : (10606,13707) }
    :param line:
    :param known_locations_dict:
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
    :param location_instructions:
    :param dependency_graph:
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
    :param location_instructions:
    :param dependency_graph:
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


def process_location_node(instruction_dict, reverse_dependency_graph, node_key):
    '''
    This function makes up for the fact that we do not add dependencies for nodes where the exact location
    has been provided in the input field. This function examines each instruction associated with the node_key
    and makes sure we associate each dependency with the node_key
    :param instruction_dict:
    :param reverse_dependency_graph:
    :return:
    '''
    if node_key in instruction_dict:
        instructions = instruction_dict[node_key]["instruction_list"]
        if len(instructions) == 1:
            return      # this node_key only has one instruction which would be the ["location", (x,y)] one.
        dependencies = instruction_dict[node_key]["dependency_list"]
        # initialize the dependency set to empty for this node_key
        for index, instruction in enumerate(instructions):
            # add the instructions dependencies to the reverse_dependency_graph
            nodes_dependencies = dependencies[index]
            for dependent_node in nodes_dependencies:
                if dependent_node in reverse_dependency_graph:
                    reverse_dependency_graph[dependent_node].add(node_key)
                else:
                    reverse_dependency_graph[dependent_node] = { node_key }


def build_reverse_dependency_graph(instruction_dict, points_known_dict, dependency_graph):
    reverse_dependency_graph = {}
    for key, dependency_list in dependency_graph.items():
        if dependency_list == set():
            # this must be a node where we started with location
            process_location_node(instruction_dict, reverse_dependency_graph, key)
        else:
            for dependent_node in dependency_list:
                if dependent_node in reverse_dependency_graph:
                    reverse_dependency_graph[dependent_node].add(key)
                else:
                    reverse_dependency_graph[dependent_node] = { key }
    return reverse_dependency_graph


def read_and_parse_input(filename):
    '''
    Process the input and create and return three data structures:
    known_locations_dict - holds all points with exact coordinates (no dependencies)
    location_instructions - location_name - point_name and each value is a dictionary with two location_name values: instruction_list
        (usually one) and dependency_list with sets mapping to each instruction.
    dependency_graph - holds the dependency dictionary, where known points are entered as set() and unknown points
        are entered as a set of points they depend on
    reverse_dependency_dict - this holds a reverse dependency graph, I should be able to build from dependency_graph ds,
        except for the fact that I leave out complete information on points that have known location from the start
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
                # add to the location_instructions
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
    reverse_dependency_dict = build_reverse_dependency_graph(instruction_dict, points_known_dict,dependency_graph )
    return points_known_dict, instruction_dict, dependency_graph, reverse_dependency_dict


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

def execute_instruction_in_reverse(node_with_instruction, missing_node, instruction, dependent_node_set, points_known_dict):
    """
    We use this function to possibly execute the instruction provided.
    We know that missing_node can be node_with_instruction
    or missing_node could be one of the dependent nodes in the instruction. It should work either way.
    :param dependent_node:
    :param point_node:
    :param instruction:
    :param points_known_dict:
    :return:
    """
    instruction_dependent_nodes = dependent_node_set
    coordinates = None
    if missing_node != node_with_instruction:
        # we need to know node_with_instruction
        if node_with_instruction in points_known_dict:
            # now check if the other (if any) is also known
            if instruction[0] == "between":
                other_node = instruction_dependent_nodes.remove(missing_node).pop()
                if other_node in points_known_dict:
                    coordinates = process_endpoint_between(points_known_dict[node_with_instruction], other_node)
            elif instruction[0] == "offset":
                offset_value = instruction[1]
                coordinates = calculate_reverse_offset(points_known_dict[node_with_instruction], offset_value)

    return coordinates

def process_unknown_node(unknown_point_node, points_known_dict, instruction_dict, reverse_dependency_graph):
    """
    We invoke this function to find the coordinates of a point when no instructions have been provided
    in the input.
    :param unknown_point_node:  The node with no instructions
    :param points_known_dict: a dictionary of nodes with known coordinates
    :param instruction_dict:  a dictionary containing a list of instructions associated with a node
    :param reverse_dependency_graph:
    :return:
    """
    if unknown_point_node not in instruction_dict:
        # there does not exist any instructions/rule to use to figure out the coordinates for point_node
        # the best we can hope for is that the node is associated with a node that is already known
        if unknown_point_node not in reverse_dependency_graph:
            # we have no information to process this point node
            return
        dependency_set = reverse_dependency_graph[unknown_point_node]   # find all instructions involving the unknown_point_node
        for dependent_node in dependency_set:
            # check all instructions associated with dependent_node, if point_node in rule check it
            instructions_dependency_list = instruction_dict[dependent_node]["dependency_list"]
            for index, dependent_node_set in enumerate(instructions_dependency_list):
                # looking for dependent set that includes our point_node
                if unknown_point_node in dependent_node_set:
                    # get instruction this point_node is associated with
                    instruction = instruction_dict[dependent_node]["instruction_list"][index]
                    coordinates = execute_instruction_in_reverse(dependent_node, unknown_point_node, instruction, dependent_node_set, points_known_dict)
                    if coordinates:
                        print(f"\n==> found coordinates for node with no instruction(s): {unknown_point_node}")
                        points_known_dict[unknown_point_node] = coordinates
                        return coordinates
                    else:
                        print(f"\n==> failed to find coordinates for {unknown_point_node} in instruction: {instruction}")


def execute_day07_puzzle_02(points_known_dict, instruction_dict, dependency_graph, reverse_dependency_graph):
    '''
    Processes the dependency graph in order and places the processed points with coordinates into the
    known_locations_dict. We will create a dependency_list from dependency_graph and process each point
    in order and place the resolved point into known_locations_dict

    :param points_known_dict:
    :param instruction_dict:
    :param dependency_graph:
    :return:
    '''
    # this is the order we use to process nodes
    dependency_list = generate_dependency_list(dependency_graph)
    # process the list in order
    for point_node in dependency_list:
        #print(f"\nprocessing point_node: {point_node}")
        if point_node not in instruction_dict:
            process_unknown_node(point_node, points_known_dict, instruction_dict, dependency_graph)
            continue    # this must be a phantom point - ignore
        # process (if possible) all instructions associated with this node
        instruction_set = instruction_dict[point_node]["instruction_list"]
        for instruction in instruction_set:
            # process only "offset" and "between"
            if instruction[0] == "offset":
                dependency_point = instruction[2]
                offset_tuple = instruction[1]
                # find offset node in known_locations_dict
                if dependency_point in points_known_dict:
                    # obtain and process
                    points_known_dict[point_node] = process_offset(offset_tuple,points_known_dict[dependency_point])
                elif point_node in points_known_dict:
                    # do a reverse offset calculation
                    points_known_dict[dependency_point] = calculate_reverse_offset(points_known_dict[point_node], offset_tuple)
            elif instruction[0] == "between":
                # ["between", "C", "D"]
                point_1 = instruction[1]
                point_2 = instruction[2]
                # check that both points are in points_knows_dict
                if point_1 in points_known_dict and point_2 in points_known_dict:
                    points_known_dict[point_node] = process_halfway_between(points_known_dict[point_1], points_known_dict[point_2])
                elif point_node in points_known_dict:
                    if point_1 in points_known_dict and point_2 not in points_known_dict:
                        # figure out point_2
                        points_known_dict[point_2] = process_endpoint_between(points_known_dict[point_node],
                                                                              points_known_dict[point_1])
                    elif point_2 in points_known_dict and point_1 not in points_known_dict:
                        #  figure out point_1
                        points_known_dict[point_1] = process_endpoint_between(points_known_dict[point_node],
                                                                              points_known_dict[point_2])
    return points_known_dict["SHOVEL"]


def all_instruction_dependencies_known(points_known_dict, dependency_set):
    '''
    Returns True if all nodes in dependency set are in known_locations_dict
    :param dependency_set:
    :return:
    '''
    for dependent_node in dependency_set:
        if dependent_node not in points_known_dict:
            return False
    return True


def try_instructions_in_reverse(instruction_dict, reverse_dependency_graph, x):
    pass


def try_instruction(instruction, x):
    pass


def resolve_node_coordinate(points_known_dict, instruction_dict, dependency_graph, reverse_dependency_graph, x):
    # we will create a recursive algorithm. Given the node_to_resolve (x) we will try to find an instruction,
    # where x is in the instruction on the left but incomplete information on the right. We will resolve
    # all incomplete information, and add to the known_locations_dict. If not found, we will find all nodes that x
    # depends on (e.g. y) and invoke resolve_node_coordinate on y by invoking this function.
    # Note: if x is not a location_name in location_instructions, we will check reverse_dependency_graph for possible way to resolve x,
    # otherwise send back None indicating no value is possible.
    print(f"\n==> node_to_resolve: {x}")
    # check if somehow, somewhere we already resolved this node
    if x in points_known_dict:
        return points_known_dict[x]

    if x in instruction_dict:
        # there exists one or more instructions we can use to determine x's coordinates
        instructions = instruction_dict[x]["instruction_list"]
        for index, instruction in enumerate(instructions):
            if not all_instruction_dependencies_known(instruction_dict[x]["dependency_list"][index]):
                # process all dependencies first
                dependency_dict = {}
                for dependency_node in instruction_dict[x]["dependency_list"][index]:
                    coordinates = resolve_node_coordinate(points_known_dict, instruction_dict, dependency_graph,
                                            reverse_dependency_graph, dependency_node)
                    points_known_dict[dependency_node] = coordinates
            # we should know all the dependencies now
            if not all_instruction_dependencies_known(instruction_dict[x]["dependency_list"][index]):
                # try an alternative/reverse method for finding x
                coordinates = try_instructions_in_reverse(instruction_dict, reverse_dependency_graph, x)
                if coordinates:
                    points_known_dict[x] = coordinates
                return coordinates
            else:
                # we have all the dependencies
                coordinates = try_instruction(instruction, x)
                points_known_dict[x] = coordinates


    return None

instruction_free_nodes = set()
def build_nodes_associated_with_target_node(target_node, visited_nodes, instruction_dict, reverse_dependency_graph):
    """
    This function produces all the nodes associated directly or indirectly with the target node
    :param target_node:
    :param visited_nodes - a set of visited nodes
    :param instruction_dict:  should be built during the input process. Has the form:
        { "node" : { "instruction_list":
                        [ ["between", "A", "B"], . . . ],
                     "dependency_list" :
                        [ {"A", "B" }, . . . ]
                    }
        }
    :return: coordinates of location_node or None if not found
    """
    #print(f"==> location_node: {location_node}")
    if target_node in visited_nodes:
        return
    visited_nodes.add(target_node)  # add this node to the list
    # process all instructions associated with this node/point
    if target_node in instruction_dict:
        dependencies = instruction_dict[target_node]["dependency_list"]
        for dependent_set in dependencies:
            #print(f"dependent_set: {dependent_set}")
            for dependent_node in dependent_set:
                #print(f"dependent_node: {dependent_node}")
                build_nodes_associated_with_target_node(dependent_node, visited_nodes, instruction_dict, reverse_dependency_graph)
    else:
        instruction_free_nodes.add(target_node)
    # process nodes that dependent on location_node
    if target_node in reverse_dependency_graph:
        dependent_nodes = reverse_dependency_graph[target_node]
        # debug
        # if location_node not in location_instructions:
        #     if len(dependent_nodes) != 2:
        #         print(f"squirlly node with more than 2 references: {location_node} and {len(dependent_nodes)}")
        # end debug
        for dependent_node in dependent_nodes:
            #print(f"dependent_node: {dependent_node}")
            build_nodes_associated_with_target_node(dependent_node, visited_nodes, instruction_dict, reverse_dependency_graph)

    return visited_nodes


def extract_instruction_with_node(instruction_node, node, instruction_dict):
    """
    find the instruction in instruction_node that includes this node (could there be more than one?)
    :param node:
    :return:
    """
    instructions = instruction_dict[instruction_node]["instruction_list"]
    if len(instructions) == 1:
        return instructions[0]
    else:
        # iterate through the instructions until the one with node is found
        for index, instruction in enumerate(instructions):
            if node in instruction_dict[instruction_node]["dependency_list"][index]:
                return instruction
    # Gee, we should never get here, but just in case send back raspberries
    return None

def process_instruction_free_nodes(points_known_dict, instruction_dict, dependency_graph, reverse_dependency_graph):
    """
    This function tries to remove ALL instruction_free_nodes
    :param points_known_dict:
    :param instruction_dict:
    :param dependency_graph:
    :param reverse_dependency_graph:
    :return:
    """
    for node in instruction_free_nodes:
        # gather up all instructions that depend on this node
        instruction_node = reverse_dependency_graph[node]
        instruction = extract_instruction_with_node(instruction_node, node)
        # let's check if there exist any other instruction with the same dependencies

if __name__ == '__main__':
    points_known_dict, instruction_dict, dependency_graph, reverse_dependency_graph \
        = read_and_parse_input("./data/day_07_puzzle_input_01.txt")
    # try to calculate as many nodes as possible
    execute_day07_puzzle_02(points_known_dict, instruction_dict, dependency_graph, reverse_dependency_graph)
    print(f"number of known points: {len(points_known_dict)}")
    print(f"number of nodes with instructions: {len(instruction_dict)}")
    target_node = "X"
    visited_nodes = set()
    build_nodes_associated_with_target_node(target_node, visited_nodes, instruction_dict, reverse_dependency_graph)
    print(f"number of nodes associated with X: {len(visited_nodes)}")
    print(f"visited_nodes: {visited_nodes}")
    print(f"number of instruction_free_nodes: {len(instruction_free_nodes)}")
    print(f"instruction_free_nodes: {instruction_free_nodes}")
    # we are only interested in processing and replacing nodes that are 'instruction_free_nodes'
    #process_instruction_free_nodes(known_locations_dict,location_instructions, dependency_graph, reverse_dependency_graph)

