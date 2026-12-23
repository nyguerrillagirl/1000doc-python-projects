import numpy as np

# 1. Define the coefficients matrix (A) and constant vector (b)
A = np.array([
    [2, 3],
    [4, -1]
])
b = np.array([8,2])

# 2. Solve for x
x = np.linalg.solve(A, b)
print(f"Solution [x,y]: {x}")

# 3. Verify the solution (checks if A @ x is close to b)
is_valid = np.allclose(A @ x, b)
print(f"Verified: {is_valid}")
