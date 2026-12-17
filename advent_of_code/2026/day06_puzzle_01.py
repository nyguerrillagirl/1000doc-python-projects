# Advent of Code - 2026 - Day 6 - Puzzle 1 and Puzzle 2 are HERE
# Obscured Airfield
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
# NOTE: The code is TERRIBLE, for some reason I forgot about creating convenience functions so I don't repeat code!!
# I will refactor when the competition is over.
# Advice: Don't try to watch AOE2 matches while coding it just slows you down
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
            # create/add list to location_node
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
    # remove the location_name top_left_corner_node from the connection_dict, since we processed its list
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

    return grid_connection_dict, find_the_middle_cell(grid_connection_dict, top_left_corner_node, top_mid_point_pos, left_mid_point_pos)


def are_coordinates_valid(provided_coordinate_dict, node, new_coordinate) -> bool:
    if node in provided_coordinate_dict:
        return provided_coordinate_dict[node] == new_coordinate

    return True


def find_top_left_node(grid_connection_dict, coordinate_dict, start_coordinate_node, provided_coordinate_dict, coordinate_movement):
    '''
    We place our start_coordinate_node into the coordinate_dict and start moving up until we reach a top-node and then
    start moving left until we find the top-corner node. While we are doing this we add items to the coordinate_dict.
    Before we add an item we check that it is not different from a matching node in provided_coordinate_dict. If it is
    we send back None, because this means the coordinate_movement guess is wrong.
    :param grid_connection_dict:
    :param provided_coordinate_dict:
    :param coordinate_movement:
    :return: top_left_node or None
    '''
    # We start our traversal with the start_coordinate_node
    current_node = start_coordinate_node                # the current node being processed to find the top-left node
    current_node_coordinates = coordinate_dict[current_node] # the current node's coordinates
    # find currrent node's grid connection links
    grid_cell_links = grid_connection_dict[current_node]
    r = coordinate_movement[0]          # to move up we use -r
    c = coordinate_movement[1]          # to move left we use -c
    # keep moving up until we find the top node in this column
    while grid_cell_links[TOP_LINK] != UNUSED_LINK:
        current_node = grid_cell_links[TOP_LINK]    # move up
        # calculate current_node coordinates , move up by using -r
        current_node_coordinates = (current_node_coordinates[0] - r, current_node_coordinates[1])
        if are_coordinates_valid(provided_coordinate_dict, current_node, current_node_coordinates):
            # add to coordinate_dict
            coordinate_dict[current_node] = current_node_coordinates
            grid_cell_links = grid_connection_dict[current_node]
        else:
            return None

    # current_node MUST be at the top-level, now move left (of -c) until we reach the top-left node
    while grid_cell_links[LEFT_LINK] != UNUSED_LINK:
        current_node = grid_cell_links[LEFT_LINK]
        current_node_coordinates = (current_node_coordinates[0], current_node_coordinates[1]-c)
        if are_coordinates_valid(provided_coordinate_dict, current_node, current_node_coordinates):
            # add this node to coordinate_dict
            coordinate_dict[current_node] = current_node_coordinates
            grid_cell_links = grid_connection_dict[current_node]
        else:
            return None

    return current_node


def process_grid_row_coordinates(grid_connection_dict, coordinate_dict, starting_left_node, provided_coordinate_dict,
                                 coordinate_movement) -> bool:
    '''
    This function processes all the cells from left-to-right. It determines the coordinates it would have
    given the coordinate_movement (r,c) and the coordinates of the current_node (should be in coordinate_dict)
    :param grid_connection_dict:
    :param coordinate_dict:
    :param current_node:
    :param provided_coordinate_dict:
    :param coordinate_movement:
    :return:
    '''
    r = coordinate_movement[0]
    c = coordinate_movement[1]
    current_node = starting_left_node
    current_node_links = grid_connection_dict[current_node]
    current_node_coordinates = coordinate_dict[current_node]
    sane_coordinates = True
    while current_node != UNUSED_LINK and sane_coordinates:
        #print(f"\n==> IN WHILE LOOP, current_node: {current_node} its coordinates: {current_node_coordinates}")
        # move to the right
        current_node = current_node_links[RIGHT_LINK]
        #print(f"\n==> current_node: {current_node}")
        if current_node != UNUSED_LINK:
            #print(f"\n==> valid current_node (not -1)")
            # determine coordinates for this node
            current_node_coordinates = (current_node_coordinates[0], current_node_coordinates[1] + c)
            if not are_coordinates_valid(coordinate_dict, current_node, current_node_coordinates):
                #print(f"\n==> found invalid coordinate for current_node: {current_node} coordinates: {current_node_coordinates}")
                sane_coordinates = False
            else:
                coordinate_dict[current_node] = current_node_coordinates
                current_node_links = grid_connection_dict[current_node]
                #print(f"\n==> adding current_node: {current_node} with coordinates: {current_node_coordinates}")

    return sane_coordinates


def find_target_coordinates(grid_connection_dict, provided_coordinate_dict, target_coordinate_node):
    # how the coordinate changes moving from top to bottom (r,?) and down (?,c)
    guesses = [(1,1), (1,-1), (-1, 1), (-1,-1)]
    start_coordinate_node = 1

    for coordinate_movement in guesses:
        # We are guessing that coor is the way things move, until we get contradiction
        health_flag = True
        r = coordinate_movement[0]
        c = coordinate_movement[1]
        # we arbitrarily select a provided node to start the processing
        coordinate_dict = { start_coordinate_node : provided_coordinate_dict[start_coordinate_node] }

        top_left_node = find_top_left_node(grid_connection_dict, coordinate_dict, start_coordinate_node, provided_coordinate_dict, coordinate_movement)
        if top_left_node:
            # determine all the other node coordinates until all processed or we find a clash
            current_node = top_left_node
            current_node_coordinates = coordinate_dict[current_node]
            while current_node != UNUSED_LINK and health_flag:
                # process all the nodes to the right of this left-most node
                health_flag = process_grid_row_coordinates(grid_connection_dict, coordinate_dict, current_node,
                                                       provided_coordinate_dict, coordinate_movement)
                if health_flag:
                    # now move down a row and process the node here than move across the row
                    previous_node = current_node
                    current_node = grid_connection_dict[current_node][BOTTOM_LINK]
                    if current_node != UNUSED_LINK:
                        # determine what this coordinate value should be
                        current_node_coordinates = (coordinate_dict[previous_node][0]+r, coordinate_dict[previous_node][1])
                        if not are_coordinates_valid(provided_coordinate_dict, current_node, current_node_coordinates):
                            health_flag = False    # this is not the right (r,c)
                        else:
                            coordinate_dict[current_node] = current_node_coordinates

            # at this point all the cells should have been processed and in coordinate_dict or we failed
            if health_flag:
                return coordinate_dict[target_coordinate_node]

    # we get here -> oh boy
    print(f"\n OH NO! DEEEESASTER!")
    return None



if __name__ == '__main__':
    grid_connection_dict, middle_cell = execute_day06_puzzle_01('./data/day_06_puzzle_input_01.txt')
    print(f"middle cell: {middle_cell}")
    provided_coordinate_dict = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    target_coordinate_node = 2026

    print(f"find_target_coordinates: {find_target_coordinates(grid_connection_dict, provided_coordinate_dict,target_coordinate_node )}")