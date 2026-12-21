# This provides a function that generates (prints) symbols for a
# solution that uses sympy

def generate_symbols(location_set: set):
    print("\n")
    for location in location_set:
        print(f"{location}_x, {location}_y = symbols(\'{location}_x {location}_y\')")


def generate_equations(instruction_dict: dict[str, dict[str, list]]):
    for location in instruction_dict:
        instruction_list = instruction_dict[location]["instruction_list"]
        for instruction in instruction_list:
            instruction_type = instruction[0]
            if instruction_type == "location":
                pass
