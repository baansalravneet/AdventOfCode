import re

import sympy


def solution(file_input):
    print("--- Day 7: Lava Flows ---")

    direct_type = r"([A-Z]+) is at (\d+),(\d+)"
    diff_type = r"([A-Z]+) is ([\+|-]\d+),([\+|-]\d+) from ([A-Z]+)"
    between_type = r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)"

    variables = {}
    equations = []

    for line in file_input:
        if match := re.search(direct_type, line):
            a_x, a_y = match.group(1) + "x", match.group(1) + "y"
            variables.setdefault(a_x, sympy.Symbol(a_x))
            variables.setdefault(a_y, sympy.Symbol(a_y))
            equations.append(sympy.Eq(variables[a_x], int(match.group(2))))
            equations.append(sympy.Eq(variables[a_y], int(match.group(3))))
        elif match := re.search(diff_type, line):
            a_x, a_y = match.group(1) + "x", match.group(1) + "y"
            b_x, b_y = match.group(4) + "x", match.group(4) + "y"
            variables.setdefault(a_x, sympy.Symbol(a_x))
            variables.setdefault(a_y, sympy.Symbol(a_y))
            variables.setdefault(b_x, sympy.Symbol(b_x))
            variables.setdefault(b_y, sympy.Symbol(b_y))
            equations.append(
                sympy.Eq(variables[a_x], variables[b_x] + int(match.group(2)))
            )
            equations.append(
                sympy.Eq(variables[a_y], variables[b_y] + int(match.group(3)))
            )
        elif match := re.search(between_type, line):
            a_x, a_y = match.group(1) + "x", match.group(1) + "y"
            b_x, b_y = match.group(2) + "x", match.group(2) + "y"
            c_x, c_y = match.group(3) + "x", match.group(3) + "y"
            variables.setdefault(a_x, sympy.Symbol(a_x))
            variables.setdefault(a_y, sympy.Symbol(a_y))
            variables.setdefault(b_x, sympy.Symbol(b_x))
            variables.setdefault(b_y, sympy.Symbol(b_y))
            variables.setdefault(c_x, sympy.Symbol(c_x))
            variables.setdefault(c_y, sympy.Symbol(c_y))
            equations.append(
                sympy.Eq(2 * variables[a_x], variables[b_x] + variables[c_x])
            )
            equations.append(
                sympy.Eq(2 * variables[a_y], variables[b_y] + variables[c_y])
            )

    solution = sympy.solve(
        equations, list(variables.values()), check=False, simplify=False
    )
    print(
        "Task 1:", f"{solution[variables['SHOVELx']]},{solution[variables['SHOVELy']]}"
    )
    print("Task 2:", f"{solution[variables['Xx']]},{solution[variables['Xy']]}")
