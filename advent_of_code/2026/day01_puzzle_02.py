# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def read_in_next_id(filename):
    '''
    This function opens fileName and yields the next id #, until none remains
    :return:
    '''
    with open(filename, "r") as f:
        for line in f:
            yield line.strip()


def day01_solution_02(dict_id):
    bottom3_list = []

    for id_value, id_count in dict_id.items():
        if len(bottom3_list) < 3:
            bottom3_list.append((id_value, id_count))
            bottom3_list = sorted(bottom3_list, key=lambda t:t[1], reverse=True)
            continue
        # at this point we have 3 ids on the list with bottom3_list[0] being the
        # smallest and bottom3_list[2] being the highest counts
        if id_count < bottom3_list[0][1]:
            bottom3_list[0] = (id_value, id_count)
            bottom3_list = sorted(bottom3_list, key=lambda t:t[1], reverse=True)

    print(bottom3_list)
    return int(bottom3_list[0][0]) * int(bottom3_list[1][0]) * int(bottom3_list[2][0])


def execute_day01_puzzle_01(datafileName):
    # Process the input
    gen = read_in_next_id(datafileName)
    dict_id = {}
    for id in gen:
        if id in dict_id:
            dict_id[id] += 1
        else:
            dict_id[id] = 1

    # find the top three ids and return the multiplication of the three
    return day01_solution_02(dict_id)


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print(execute_day01_puzzle_01('./data/day_01_puzzle_input_01.txt'))
    #print(execute_day01_puzzle_01('./data/day_01_puzzle_input_test_01.txt'))

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
