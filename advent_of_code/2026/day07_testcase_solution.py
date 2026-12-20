from sympy import symbols, Eq, solve
def main():
    # Define the X coordinates of our five locations
    Ax, Bx, Cx, Dx, Ex = symbols("Ax Bx Cx Dx Ex")
    # Define the Y coordinates
    Ay, By, Cy, Dy, Ey = symbols("Ay By Cy Dy Ey")
    # Build the equations for X coordinates
    equations_x = [
        Eq(Ax, 0),                 # A is at 0,0
        Eq(Dx, 2),                 # D is at 2,0
        Eq(2 * Ax, Bx + Cx),      # A is between B and C
        Eq(2 * Dx, Bx + Ex),      # D is between B and E
        Eq(2 * Cx, Dx + Ex)       # C is between D and E
    ]
    # Build the equations for Y coordinates
    equations_y = [
        Eq(Ay, 0),
        Eq(Dy, 0),
        Eq(2 * Ay, By + Cy),
        Eq(2 * Dy, By + Ey),
        Eq(2 * Cy, Dy + Ey)
    ]
    # Solve both systems
    solution_x = solve(
        equations_x,
        [Ax, Bx, Cx, Dx, Ex],
        dict=True
    )
    solution_y = solve(
        equations_y,
        [Ay, By, Cy, Dy, Ey],
        dict=True
    )
    # Check whether solutions exist
    if not solution_x or not solution_y:
        print("No solution found.")
        return
    # Extract the solutions
    sx = solution_x[0]
    sy = solution_y[0]
    # Display coordinates
    locations = {
        "A": (Ax, Ay),
        "B": (Bx, By),
        "C": (Cx, Cy),
        "D": (Dx, Dy),
        "E": (Ex, Ey)
    }
    print("Calculated coordinates:")
    for name, (x, y) in locations.items():
        print(f"{name} = ({sx[x]}, {sy[y]})")
if __name__ == "__main__":
    main()
