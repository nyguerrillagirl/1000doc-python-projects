# Advent of Code - 2026 - Day 2 - Puzzle 2
# Fulminating Farmland - Part 2
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
from day02_puzzle_01 import execute_day02_puzzle_01

# main repeating sequence -> roygbv
# used to quickly find position of color in waypoints
COLOR_POS_DICT = { "r" : 1,
              "o" : 2,
              "y" : 3,
              "g" : 4,
              "b" : 5,
              "v" : 6 }

COLOR_POS_REV_DICT = {
    1 : "r",
    2 : "o",
    3 : "y",
    4 : "g",
    5 : "b",
    6 : "v"
}


def read_in_data(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()


def execute_day02_puzzle_02(robot_program):
    # reorganization the robot_program to maximize total_distance
    total_count = len(robot_program)
    new_robot_program = ""
    color_count_dict = {
        "r": 0,
        "o": 0,
        "y": 0,
        "g": 0,
        "b": 0,
        "v": 0}
    # Now process robot_program - count number of times we see color 'c'
    for color in robot_program:
        color_count_dict[color] += 1

    # We will start with "r"
    current_rev_key = 1
    current_rev_color_value = COLOR_POS_REV_DICT[current_rev_key]
    while total_count != 0:
        # check if the current_rev_key_color_value is in the robot_program
        if color_count_dict[current_rev_color_value] != 0:
            # process this color by adding the color to the new_robot_program COUNT times
            new_robot_program += current_rev_color_value * color_count_dict[current_rev_color_value]
            total_count -= color_count_dict[current_rev_color_value]

        # figure out next color to consider
        current_rev_key = ((COLOR_POS_DICT[current_rev_color_value] - 2 + 6) % 6) + 1
        current_rev_color_value = COLOR_POS_REV_DICT[current_rev_key]

    return execute_day02_puzzle_01(new_robot_program)


if __name__ == '__main__':
    robot_program = read_in_data('./data/day_02_puzzle_input_01.txt')
    print(f"Total distance: {execute_day02_puzzle_02(robot_program)}")
