# Advent of Code - 2026 - Day 2 - Puzzle 1
# Fulminating Farmland
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion

# main repeating sequence -> roygbv
# used to quickly find position of color in waypoints
COLOR_POS_DICT = { "r" : 1,
              "o" : 2,
              "y" : 3,
              "g" : 4,
              "b" : 5,
              "v" : 6 }

def read_in_data(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()


def execute_day02_puzzle_01(robot_program):
    total_distance = 0           # holds the total distance traveled by the robot
    current_robot_position = 0   # holds current position of the robot in waypoints
    first_color = True           # Used to determine if we check previous main repeating sequence
    for color in robot_program:
        # print(f"processing color: {color}")
        if first_color:
            # special case for when we start the processing
            if color == 'r':
                total_distance = 6
                current_robot_position = COLOR_POS_DICT[color]
            else:
                current_robot_position = COLOR_POS_DICT[color]
                total_distance += (current_robot_position-1)
            first_color = False
        else:
            # One of two possibilities: we stay in current sequence or move to the next sequence
            if COLOR_POS_DICT[color] > current_robot_position:
                # virtually stay in current main repeating sequence
                total_distance += (COLOR_POS_DICT[color] - current_robot_position)
                current_robot_position = COLOR_POS_DICT[color] # move position up
            else:
                # virtually move to the next repeating sequence
                left_over = 6 - current_robot_position
                total_distance += left_over + COLOR_POS_DICT[color]
                current_robot_position = COLOR_POS_DICT[color]

        # print(f"==> total_distance: {total_distance}")
    return total_distance


if __name__ == '__main__':
    robot_program = read_in_data('./data/day_02_puzzle_input_01.txt')
    print(f"Total distance: {execute_day02_puzzle_01(robot_program)}")
