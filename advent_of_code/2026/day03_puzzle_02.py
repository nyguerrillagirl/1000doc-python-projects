# Advent of Code - 2026 - Day 3 - Puzzle 2
# Foggy Forest
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
from itertools import combinations
import time

def read_and_process_input(datafile):
    row_dict = {}
    col_dict = {}
    points = []         # list of all points in the input file
    # read in a line at a time and build row_dict and col_dict
    with open(datafile, "r") as f:
        row_count = -1
        for line in f:
            row_count += 1      # processing row i
            # build out row (if it has any trees)
            if '#' in line:     # only process lines with trees
                # track all the columns with trees in this row
                col_list = []
                for col_count, ch in enumerate(line):
                    if '#' == ch:
                        points.append( (row_count, col_count) )
                        col_list.append(col_count)

                        # now find / or add to col_dict col_count the row = row_count
                        if col_count in col_dict:
                            col_dict[col_count].append(row_count)
                        else:
                            col_dict[col_count] = [row_count]

                row_dict[row_count] = col_list

    return points, row_dict, col_dict


def do_points_exist(col_dict, bottom_left, bottom_right):
    '''
    This function returns True if the bottom_left and bottom_right positions exist
    :param col_dict: A dictionary of all columns
    :param bottom_left: a tuple (r,c) representing the bottom_left point of our candidate square
    :param bottom_right: a tuple (r, c2) representing the bottom_right point of our candidate square
    :return: a boolean value of True if bottom_left and bottom_right exist in our col_dict
    '''
    result = True

    # first check bottom_left
    r, c = bottom_left
    r1, c1 = bottom_right
    # check that col_dict[c] exists
    if c in col_dict:
        if r not in col_dict[c]:
            return False
    else:
        return False

    if c1 in col_dict:
        if r1 not in col_dict[c1]:
            return False
    else:
        return False

    return result


def execute_day03_puzzle_02(datafile):
    # Process the input
    points, row_dict, col_dict = read_and_process_input(datafile)

    # set of four points making up a rectangle we found
    square_set = set()

    # Pick every pair of points
    for (r1, c1), (r2, c2) in combinations(points, 2):
        # calculate v
        v = (r2 - r1, c2 - c1)
        #v_prime = (v[1], -v[0])     # this is adjusted for the orientation of our grid

        # determine the other two points should be and check
        p3 = (r1 + v[1], c1 - v[0])
        p4 = (r2 + v[1], c2 - v[0])
        if do_points_exist(col_dict, p3, p4):
            # add all points to square_set
            square_points = [(r1, c1), (r2, c2), p3, p4]
            normalized_square_key = tuple(sorted(square_points))
            if normalized_square_key not in square_set:
                square_set.add(normalized_square_key)

    return len(square_set)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    start = time.perf_counter()
    result = execute_day03_puzzle_02('./data/day_03_puzzle_input_01.txt')
    end = time.perf_counter()
    print(f"Elapsed time: { end - start:.6f} seconds returned {result}")