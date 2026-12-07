# Advent of Code - 2026 - Day 6 - Puzzle 1
# Obscured Airfield
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
import sys
from collections import deque

# Used to access correct grid node list position
TOP_LINK = 0
RIGHT_LINK = 1
BOTTOM_LINK = 2
LEFT_LINK = 3

UNUSED_LINK = -1
UNKNOWN_LINK = 0

def read_and_parse_input(filename):
    connection_dict = {}
    with open(filename, "r") as f:
        for line in f:
            # extract target node
            split_line = line.split("-")
            target_node = int(split_line[0].strip())
            # build connection node list
            connection_list = [int(x) for x in split_line[1].split(",")]
            # create/add list to target_node
            if target_node in connection_dict:
                connection_dict[target_node].extend(connection_list)
            else:
                connection_dict[target_node] = connection_list
            # create/add to target node to each node in connection node list
            for connection_node in connection_list:
                if connection_node in connection_dict:
                    connection_dict[connection_node].append(target_node)
                else:
                    connection_dict[connection_node] = [target_node]

        return connection_dict


def find_corner_nodes(connection_dict):
    corner_node_list = []
    for key, value in connection_dict.items():
        if len(value) == 2:
            corner_node_list.append(key)

    return corner_node_list


def find_lowest_connection_node(connection_dict, adjacent_connection_list):
    min_connection_node_cardinality = sys.maxsize
    min_connection_node = -1
    for connection_node in adjacent_connection_list:
        cardinality = len(connection_dict[connection_node])
        if cardinality < min_connection_node_cardinality:
            min_connection_node = connection_node
            min_connection_node_cardinality = cardinality

    return min_connection_node


def has_only_one_unknown_node(node_links):
    '''
    checks if the node_links only contains one UNKNOWN_LINK (then we can process it!), otherwise send back False
    :param new_node_left_link_node:
    :return:
    '''
    count = 0
    for link in node_links:
        if link == UNKNOWN_LINK:
            count += 1

    return count == 1


def find_the_middle_cell(grid_connection_dict, top_left_corner_node, top_mid_point_pos, left_mid_point_pos):
    '''
    Start traversing the grid starting at the top_left_corner, move right for  top_left_corner_node-1 steps
    From that node move down until left_mid_point_pos-1 reached => you have reached the middle cell
    :param grid_connection_dict:
    :param top_left_corner_node:
    :param top_mid_point_pos:
    :param left_mid_point_pos:
    :return:
    '''
    current_node = top_left_corner_node
    current_links = grid_connection_dict[current_node]
    for right_step in range(top_mid_point_pos-1):
        current_node = current_links[RIGHT_LINK]
        current_links = grid_connection_dict[current_node]

    # at this point we are at the top cell position. Now move down
    for down_step in range(left_mid_point_pos-1):
        current_node = current_links[BOTTOM_LINK]
        current_links = grid_connection_dict[current_node]

    return current_node


def execute_day06_puzzle_01(filename):
    connection_dict = read_and_parse_input(filename)
    grid_connection_dict = {}
    queue = deque()             # holds all nodes in grid_connection where node only has 1 UNKNOWN LINK
    # find all corner nodes
    corner_nodes = find_corner_nodes(connection_dict)

    # as a check let's make sure we only have 4 corner_nodes
    if len(corner_nodes) != 4:
        print("==> something is wrong with our grid")
        return -1

    # regard this corner node as the top-left grid corner node (it really should not matter)
    top_left_corner_node = corner_nodes[0]  # this is an arbitrary pick
    #print(f"\ntop_left_corner_node: {top_left_corner_node}")
    # get this corner_node's connections, make one the right-link the other the bottom-link, the rest is -1
    adjacent_cells = connection_dict[top_left_corner_node]  # len(adjacent_cells) == 2 (definition of corner node)

    # we arbitrarily set one to right-link and the other to bottom-link
    node_link_list = [UNUSED_LINK, adjacent_cells[0], adjacent_cells[1], UNUSED_LINK]
    grid_connection_dict[top_left_corner_node] = node_link_list

    # do connection clean up
    # remove the key top_left_corner_node from the connection_dict, since we processed its list
    del connection_dict[top_left_corner_node]

    # remove the top_left_corner_node from each adjacent cell list
    for cell in adjacent_cells:
        connection_dict[cell].remove(top_left_corner_node)

    # track the nodes visited on each side
    top_side_nodes = [top_left_corner_node]

    # process all nodes on the top side
    left_side_node = top_left_corner_node   # tracks the node on the left of the node we are processing
    # we always move right on the top side
    top_side_node_processing = grid_connection_dict[left_side_node][RIGHT_LINK]
    stop_processing = False
    # All top nodes (not corners have top-link = -1 and right-link and bottom-link = UNKNOWN and a left-link is
    # left_side_node. A top-node corner has top-link and right-link to -1 => WE STOP PROCESSING
    while not stop_processing:
        #print(f"\n==> Processing top_side_node_processing: {top_side_node_processing}")
        # place on the list of top_side_nodes
        top_side_nodes.append(top_side_node_processing)
        # find all the connections associated with top_side_node_processing
        adjacent_cells = connection_dict[top_side_node_processing]
        # extract the one with lowest cardinality, this MUST BE THE ONE TO USE
        lowest_connection_node = find_lowest_connection_node(connection_dict, adjacent_cells)
        # create grid node for this connection_node
        if top_side_node_processing in corner_nodes:
            #print(f"\n==>encountered top-corner node: {top_side_node_processing}")
            # note: we do not use the lowest_connection_node since it must be the bottom-link node
            node_link_list = [UNUSED_LINK, UNUSED_LINK, UNKNOWN_LINK, left_side_node]
            stop_processing = True
        else:
            #print(f"\n==>encountered top-node (not a corner): {top_side_node_processing}")
            node_link_list = [UNUSED_LINK, lowest_connection_node, UNKNOWN_LINK , left_side_node]
            # update the connection_dict
            connection_dict[top_side_node_processing].remove(lowest_connection_node)
            connection_dict[lowest_connection_node].remove(top_side_node_processing)

        # Add new grid information
        #print(f"\n==> adding top_side_node_processing {top_side_node_processing} to grid")
        grid_connection_dict[top_side_node_processing] = node_link_list

        # get ready for the next round
        left_side_node = top_side_node_processing
        top_side_node_processing = grid_connection_dict[left_side_node][RIGHT_LINK]

    top_mid_point_pos = (len(top_side_nodes) // 2) + 1


    # process all side nodes
    left_side_nodes = [top_left_corner_node]
    left_side_node = top_left_corner_node
    # we always move down
    left_side_node_processing = grid_connection_dict[top_left_corner_node][BOTTOM_LINK]
    #print(f"\n==> left_side_node_processing: {left_side_node_processing}")
    stop_processing = False
    # All side nodes (not corners have top-link = top_side_node and right-link and bottom-link = UNKNOWN and a left-link is
    # -1. A bottom-node corner has bottom-link and left-link to -1 => WE STOP PROCESSING
    while not stop_processing:
        # place on list of left side nodes
        left_side_nodes.append(left_side_node_processing)
        # find all the connections associated with left_side_node_processing
        adjacent_cells = connection_dict[left_side_node_processing]
        # extract the one with lowest cardinality, this MUST BE THE ONE TO USE
        lowest_connection_node = find_lowest_connection_node(connection_dict, adjacent_cells)
        # create grid node for this connection_node
        if left_side_node_processing in corner_nodes:
            #print(f"\n==>encountered top-corner node: {top_side_node_processing}")
            # note: we do not use the lowest_connection_node since it must be the bottom-link node
            node_link_list = [left_side_node, UNKNOWN_LINK, UNUSED_LINK, UNUSED_LINK ]
            stop_processing = True
        else:
            #print(f"\n==>encountered top-node (not a corner): {top_side_node_processing}")
            node_link_list = [left_side_node, UNKNOWN_LINK, lowest_connection_node,  UNUSED_LINK]
            # update the connection_dict
            connection_dict[left_side_node_processing].remove(lowest_connection_node)
            connection_dict[lowest_connection_node].remove(left_side_node_processing)

        # Add new grid information
        #print(f"\n==> adding top_side_node_processing {top_side_node_processing} to grid")
        grid_connection_dict[left_side_node_processing] = node_link_list

        # get ready for the next round
        left_side_node = left_side_node_processing
        # print(f"\nleft_side_node: {left_side_node}")
        left_side_node_processing = grid_connection_dict[left_side_node][BOTTOM_LINK]

    left_mid_point_pos = (len(left_side_nodes) // 2) + 1

    # add to the processing queue all top node except the top_left_corner_node
    for node in top_side_nodes:
        if node != top_left_corner_node:
            queue.append(node)

    # This builds to entire grid by only processing/examining a node where there is
    # only one possible candidate
    while queue:
        #print(f"queue: {queue}")
        node_2_process = queue.popleft()
        #print(f"\n==> node_2_process: {node_2_process}")
        # we want to fill in the down/bottom position.
        adjacent_cells = connection_dict[node_2_process]
        if not adjacent_cells:
            # this is the last corner node!
            grid_connection_dict[node_2_process][BOTTOM_LINK] = UNUSED_LINK
            del connection_dict[node_2_process]
            continue
        #print(f"\nadjacent_cells: {adjacent_cells}")
        if len(adjacent_cells) != 1:
            print(f"\n *** WHAT! ***")
            return -1
        # obtain the node_2_process left/bottom node value, this will be the left_link for the new
        # node we are adding
        new_node_left_link_node = grid_connection_dict[grid_connection_dict[node_2_process][LEFT_LINK]][BOTTOM_LINK]
        is_bottom_of_grid = False

        # create a new node and attach to node_2_process
        new_node = adjacent_cells[0]
        # have we reached a right-end node?
        if grid_connection_dict[node_2_process][RIGHT_LINK] == UNUSED_LINK:
            new_node_links = [node_2_process, UNUSED_LINK, UNKNOWN_LINK, new_node_left_link_node]
        elif grid_connection_dict[new_node_left_link_node][BOTTOM_LINK] == UNUSED_LINK:
            new_node_links = [node_2_process, UNKNOWN_LINK, UNUSED_LINK, new_node_left_link_node]
        else:
            new_node_links = [node_2_process, UNKNOWN_LINK, UNKNOWN_LINK, new_node_left_link_node]

        # add new grid node
        grid_connection_dict[new_node] = new_node_links

        # update and check (to place on queue) the new_node_left_link
        #print(f"==> new_node_left_link_node: {new_node_left_link_node}")
        #print(f"==> grid_connection_dict[new_node_left_link_node]: {grid_connection_dict[new_node_left_link_node]}")
        grid_connection_dict[new_node_left_link_node][RIGHT_LINK] = new_node
        if has_only_one_unknown_node(grid_connection_dict[new_node_left_link_node]):
            queue.append(new_node_left_link_node)

        if grid_connection_dict[node_2_process][RIGHT_LINK] == UNUSED_LINK:
            queue.append(new_node)

        # update node_2_process BOTTOM_LINK to point to new_node
        grid_connection_dict[node_2_process][BOTTOM_LINK] = new_node

        # update ALL connection_dict [list] for node_2_process, bottom_node and new_node_left_link_node
        del connection_dict[node_2_process]    # remove the node with no remaining connections to process
        connection_dict[new_node].remove(node_2_process)    # remove top node from new_node
        connection_dict[new_node].remove(new_node_left_link_node)
        connection_dict[new_node_left_link_node].remove(new_node)
        if len(connection_dict[new_node_left_link_node]) == 0:
            del connection_dict[new_node_left_link_node]

    return find_the_middle_cell(grid_connection_dict, top_left_corner_node, top_mid_point_pos, left_mid_point_pos)


if __name__ == '__main__':
    print(execute_day06_puzzle_01('./data/day_06_puzzle_input_01.txt'))