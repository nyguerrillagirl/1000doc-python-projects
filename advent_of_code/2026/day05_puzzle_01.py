# Advent of Code - 2026 - Day 5 - Puzzle 1
# Rhythmic Factory
# See https://github.com/nyguerrillagirl/1000doc-docs/tree/main/repo_docs/1000doc-python-projects/advent_of_code/2026
# for documentation and discussion

from itertools import product


def execute_day05_puzzle_01(original_button_list):
    total_sum = 0
    numbers_seen = set()
    display = "0"
    for buttons in list(product(original_button_list, repeat=3)):
        new_display_value = process_current_button(display, buttons)
        display_number = int(new_display_value)
        if display_number not in numbers_seen:
            numbers_seen.add(display_number)
            total_sum += display_number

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
        return '0'      # handles the attempt to divide by 0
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
        return new_display[:len_of_display-1]


def append_to_display(new_display, button):
    if new_display == "0":
        return button
    else:
        return new_display + button


def process_current_button(current_display, button_sub_list):
    new_display = current_display
    for button in button_sub_list:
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
    print(button_list)
    print(execute_day05_puzzle_01(button_list))