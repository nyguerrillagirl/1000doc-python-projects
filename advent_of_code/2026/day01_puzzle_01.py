#  Advent of Code - 2026 - Day 1 - Puzzle 1
# This is a very inefficient way of solving the puzzle but it works and puzzle #2
# is not much different

def read_in_next_id(filename):
    '''
    This function opens fileName and yields the next id #, until none remains
    :return:
    '''
    with open(filename, "r") as f:
        for line in f:
            yield line.strip()


def day01_solution(dict_id):
    top3_list = []      # tracks the top 3 ids (by count), entry is a tuple: (id, count)
    # iterate through the dictionary and keep track of top 3 (id, count) elements
    # seen so far
    for id_value, id_count in dict_id.items():
        if len(top3_list) < 3:
            # just place the first 3 into the top3_list
            top3_list.append((id_value, id_count))
            # keep the list sorted from lowest..highest seen so far
            top3_list = sorted(top3_list, key=lambda t:t[1])
            continue
        # at this point we have 3 ids on the list with top3_list[0] being the
        # smallest and top3_list[2] being the highest counts
        if id_count > top3_list[0][1]:
            # the current (id_value, id_count) should be part of the top three
            top3_list[0] = (id_value, id_count)
            top3_list = sorted(top3_list, key=lambda t:t[1])

    #print(top3_list)
    # return the multiplication of the top 3 ids (the counts were used to get on the list)
    return int(top3_list[0][0]) * int(top3_list[1][0]) * int(top3_list[2][0])


def execute_day01_puzzle_01(datafileName):
    # Process the input
    gen = read_in_next_id(datafileName)
    dict_id = {}
    # build a dictionary where location_name: id and value: count
    for id in gen:
        if id in dict_id:
            dict_id[id] += 1
        else:
            dict_id[id] = 1

    # find the top three ids and return the multiplication of the three id's
    return day01_solution(dict_id)


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print(execute_day01_puzzle_01('./data/day_01_puzzle_input_01.txt'))
    #print(execute_day01_puzzle_01('./data/day_01_puzzle_input_test_01.txt'))


