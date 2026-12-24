# test cases for 2026 day 7 part 2
from day07_puzzle_02b import (
    read_and_parse_input
)
import day07_puzzle_02b


def test_001():
    read_and_parse_input("../data/day_07_puzzle_input_test_01.txt")
    assert len(day07_puzzle_02b.location_instructions) == 8
    assert len(day07_puzzle_02b.location_set) == 9