# Advent of Code - 2026 - Day 5 - Puzzle 2
# Rhythmic Factory
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion

from collections import deque


def generate_child_nodes(node_under_consideration, original_button_list):
    '''
    This function returns a list of tuples (current_display, button_operation, new_display_value)
    using the node_under_consideration that has the same format.

    :param node_under_consideration:
    :param original_button_list:
    :return:
    '''
    node_list = []
    current_display = node_under_consideration[2]
    for button_op in original_button_list:
        # apply the button_operation to the current_display
        new_display_value = process_current_button(current_display, button_op)
        # create a node and add to list
        new_node = (current_display, button_op, new_display_value)
        node_list.append(new_node)

    return node_list


def execute_day05_puzzle_02(original_button_list):
    total_sum = 0
    visited = set()
    visited.add(0)      # we start with a display of '0'
    queue = deque()
    first_node = ('0', '-', '0')
    queue.append(first_node)
    while queue:
        # remove a queue item
        node_under_consideration = queue.popleft()
        # add the result_display to the total_sum
        node_list = generate_child_nodes(node_under_consideration, original_button_list)
        #print(f"\n==>nodes_returned: {node_list}")
        for node in node_list:
            if len(node[2]) > 4:
                continue            # skip nodes where display is larger than 4 digits (will just repeat)
            new_display_value = int(node[2])
            if new_display_value not in visited:
                visited.add(new_display_value)       # remember we have seen this display number
                queue.append(node)  # only queue up if the display value is a number never seen before
                total_sum += new_display_value
        #print(f"\n==> QUEUE: {queue}")
    return total_sum


def multiply(display, button) -> str:
    # convert display into a number
    display_number = int(display)
    # extract the number
    mult_number = int(button[1])
    display_number *= mult_number
    return str(display_number)


def divide(display, button):
    # convert display into a number
    display_number = int(display)
    # extract the number to divide by
    div_number = int(button[1])
    if div_number == '0':
        return '0'  # handles the attempt to divide by 0
    display_number = display_number // div_number
    return str(display_number)


def replace_digit(display, button):
    source_digit = button[0]
    target_digit = button[3]
    return display.replace(source_digit, target_digit)


def dec_2_oct_2_dec(display):
    display_number = int(display)
    octal_number = int(format(display_number, 'o'))
    return str(octal_number)


def backspace(new_display):
    len_of_display = len(new_display)
    if len_of_display == 1:
        return "0"
    else:
        # remove right-most digit
        return new_display[:len_of_display - 1]


def append_to_display(new_display, button):
    if new_display == "0":
        return button
    else:
        return new_display + button


def process_current_button(current_display, button):
    new_display = current_display
    if '*' in button:
        new_display = multiply(new_display, button)
    elif '/' in button:
        new_display = divide(new_display, button)
    elif '->' in button:
        new_display = replace_digit(new_display, button)
    elif button == 'oct':
        new_display = dec_2_oct_2_dec(new_display)
    elif button == 'bksp':
        new_display = backspace(new_display)
    else:
        # just append number on the button to the display
        new_display = append_to_display(new_display, button)

    return new_display


def read_in_data(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.readline().rstrip("\n")


# Press the green button in the gutter to run the script.
def read_and_parse_input(filename):
    line = read_in_data(filename)
    line = line.replace('[', '')
    line = line.replace(']', '')
    return line.split(' ')


if __name__ == '__main__':
    button_list = read_and_parse_input('./data/day_05_puzzle_input_01.txt')
    #print(button_list)
    print(execute_day05_puzzle_02(button_list))