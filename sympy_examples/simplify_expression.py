import sympy as sp

# Declare the symbol
x = sp.symbols('x')

# Create an algebraic expression
expr = 4*x**2 + 2*x + 2 + 2*x + 4*x**2

# Simplify the expression
simplified_expr = sp.simplify(expr)

print("Simplified expression:", simplified_expr)
