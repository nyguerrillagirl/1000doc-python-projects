from day05_puzzle_02 import (
    process_current_button,
    generate_child_nodes,
    execute_day05_puzzle_02
)


def test_001():
    # test updated version of process_current_button
    display = "0"
    button = "8"
    assert process_current_button(display, button) == "8"


def test_002():
    # test updated version of process_current_button
    display = "122"
    button = "/2"
    assert process_current_button(display, button) == "61"


def test_003():
    button_list = ["9", "*9", "oct"]
    node_under_consideration = ("0", '-', "0")
    node_list = generate_child_nodes(node_under_consideration, button_list)
    assert len(node_list) == 3
    assert node_list[0] == ("0", "9", "9")
    assert node_list[1] == ("0", "*9", "0")
    assert node_list[2] == ("0", "oct", "0")


def test_004():
    button_list = ['9', '*9', '/2', '1->9', 'oct', 'bksp']
    assert execute_day05_puzzle_02(button_list) == 35332647
