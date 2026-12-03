from day02_puzzle_02 import execute_day02_puzzle_02


def test_001():
    robot_program = "rybryb"
    assert execute_day02_puzzle_02(robot_program) == 32


def test_002():
    robot_program = "vrvbvg"
    assert execute_day02_puzzle_02(robot_program) == 33


def test_003():
    robot_program = "groovyyoyo"
    assert execute_day02_puzzle_02(robot_program) == 55


def test_004():
    robot_program = "roygbvroygbvroygbv"
    assert execute_day02_puzzle_02(robot_program) == 103