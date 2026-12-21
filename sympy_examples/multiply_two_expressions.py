import sympy as sp

# Symbol Variables
x = sp.symbols('x')

# Define an expression with parenthesis
expr = (x + 1)*(x - 2)

# Expand the expression
expanded_expr = sp.expand(expr)
print(expanded_expr)