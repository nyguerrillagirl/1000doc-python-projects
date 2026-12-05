# Advent of Code - 2026 - Day 4 - Puzzle 1
# Perilous Pier
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion
import math


def read_in_next_barcode(filename):
    '''
    This function opens fileName and yields the next barcode #, until none remains
    :return:
    '''
    with open(filename, "r") as f:
        for line in f:
            yield line.strip()


def check_period(s, period):
    pattern = ['?'] * period

    for i, ch in enumerate(s):
        if ch == '?':
            continue

        p = i % period

        if pattern[p] == '?':
            pattern[p] = ch
        elif pattern[p] != ch:
            return None  # contradiction

    return ''.join(pattern)


def find_unique_colors(barcode):
    unique_color_set = set()
    for color in barcode:
        if color != '?' and color not in unique_color_set:
            unique_color_set.add(color)

    return unique_color_set


# not needed
def construct_barcode_guess(instructions, min_instructions, barcode_len):
    repeat_value = math.ceil(barcode_len / min_instructions)
    instruction_guess = instructions * repeat_value
    instruction_guess = instruction_guess[:barcode_len]
    return instruction_guess


# not needed - combined in check_period
def check_for_simple_consistency(barcode, instruction_barcode_guess):
    '''
    This function checks that all colors in barcode matches all colors in instruction_barcode_guess
    We assume len(barcode) == len(instruction_barcode_guess)
    :param barcode:
    :param instruction_barcode_guess:
    :return: True if instruction_barcode_guess matches barcode, that is no clashes found
    '''
    for c1, c2 in zip(barcode, instruction_barcode_guess):
        if c1 != '?' and c2 != '?' and c1 != c2:
            return False

    return True


# not needed
def check_question_mark_replacement_consistency(barcode, instructions, instruction_barcode_guess):
    '''
    This function builds possible replacement for '?' in the barcode, if the instructions
    map the same '?' position into more than one color than we send back False, otherwise True
    :param barcode:
    :param instructions:
    :param instruction_barcode_guess:
    :return:
    '''
    # Build a list containing ? in the instructions, initialize with -1
    pass


# not needed
def instructions_consistent(barcode, instructions, min_instructions):
    barcode_len = len(barcode)
    instruction_barcode_guess = construct_barcode_guess(instructions, min_instructions, barcode_len)
    if check_for_simple_consistency(barcode, instruction_barcode_guess) \
            and check_question_mark_replacement_consistency(barcode, instructions, instruction_barcode_guess):
        return True

    return False


def find_min_instructions(barcode) -> int:
    num_unique_colors = find_unique_colors(barcode)
    if len(num_unique_colors) == 0:     # The barcode must have been all '?'
        return 1

    min_instructions = len(num_unique_colors)
    for period in range(min_instructions, len(barcode) + 1):
        subset = check_period(barcode, period)
        if subset is not None:
            return period

    return min_instructions


def execute_day04_puzzle_01(datafileName):
    gen = read_in_next_barcode(datafileName)
    total_instructions = 0
    for barcode in gen:
        total_instructions += find_min_instructions(barcode)

    return total_instructions


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print(execute_day04_puzzle_01('./data/day_04_puzzle_input_01.txt'))