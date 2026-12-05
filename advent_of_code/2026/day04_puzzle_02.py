# Advent of Code - 2026 - Day 4 - Puzzle 2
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


def find_min_instructions(barcode) -> int:
    num_unique_colors = find_unique_colors(barcode)
    if len(num_unique_colors) == 0:     # The barcode must have been all '?'
        return 1

    min_instructions = len(num_unique_colors)
    instructions = barcode[:min_instructions]
    for period in range(min_instructions, len(barcode) + 1):
        subset = check_period(barcode, period)
        if subset is not None:
            return period

    return min_instructions


def execute_day04_puzzle_02(datafilename):
    gen = read_in_next_barcode(datafilename)
    total_instructions = 0
    barcode = ""
    for barcode_piece in gen:
        barcode += barcode_piece

    total_instructions += find_min_instructions(barcode)

    return total_instructions


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print(execute_day04_puzzle_02('./data/day_04_puzzle_input_01.txt'))