# This provides a function that generates (prints) symbols for a
# solution that uses sympy

def generate_symbols(location_set: set):
    print("\n")
    for location in location_set:
        print(f"{location}_x, {location}_y = symbols(\'{location}_x {location}_y\')")

