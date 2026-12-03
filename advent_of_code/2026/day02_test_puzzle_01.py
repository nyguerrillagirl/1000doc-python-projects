from day02_puzzle_01 import execute_day02_puzzle_01


def test_001():
    robot_program = "obbvb"
    assert execute_day02_puzzle_01(robot_program) == 16


def test_002():
    robot_program = "roygbv"
    assert execute_day02_puzzle_01(robot_program) == 11


def test_003():
    robot_program = "vbgyor"
    assert execute_day02_puzzle_01(robot_program) == 30


def test_004():
    robot_program = "vvvvvv"
    assert execute_day02_puzzle_01(robot_program) == 35