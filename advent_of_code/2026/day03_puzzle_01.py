# Advent of Code - 2026 - Day 3 - Puzzle 1
# Foggy Forest
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion


def read_and_process_input(datafile):
    row_dict = {}
    col_dict = {}

    max_row = -1        # tracks the highest row seen
    max_col = -1        # tracks the highest col seen

    # read in a line at a time and build row_dict and col_dict
    with open(datafile, "r") as f:
        row_count = -1
        for line in f:
            row_count += 1      # processing row i
            # build out row (if it has any trees)
            if '#' in line:     # only process lines with trees
                # adjust max_row
                if row_count > max_row:
                    max_row = row_count

                # track all the columns with trees in this row
                col_list = []
                for col_count, ch in enumerate(line):
                    if '#' == ch:
                        col_list.append(col_count)
                        # now find / or add to col_dict col_count the row = row_count
                        if col_count in col_dict:
                             col_dict[col_count].append(row_count)
                        else:
                             col_dict[col_count] = [row_count]

                        if col_count > max_col:
                            max_col = col_count

                row_dict[row_count] = col_list

    return row_dict, col_dict, max_row, max_col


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


def execute_day03_puzzle_01(datafile):
    # Process the input
    row_dict, col_dict, max_row, max_col = read_and_process_input(datafile)
    total_number_of_squares = 0
    # Process each entry in row_dict to find square
    for row, col_list_in_row in row_dict.items():
        if row == max_row:
            break           # no more squares exist
        # iterate through each col_list_in_row
        for col in col_list_in_row:
            if col == max_col:
                break
            # top-left candidate (row, col)
            for col2 in col_list_in_row:
                if col2 <= col:
                    continue
                else:
                    # found a candidate for top-right (row, col2)
                    w = col2 - col
                    # determine the bottom-left and bottom-right points and check if they exist
                    bottom_left = (row+w, col)
                    if bottom_left[0] > max_row or bottom_left[1] > max_col:
                        continue
                    bottom_right = (row+w, col2)

                    if do_points_exist(col_dict, bottom_left, bottom_right):
                        total_number_of_squares += 1

    return total_number_of_squares


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print(execute_day03_puzzle_01('./data/day_03_puzzle_input_01.txt'))