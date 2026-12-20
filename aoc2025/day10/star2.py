import re
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def parse(line):
    b = np.array([int(x) for x in re.search(r"\{([^}]+)\}", line).group(1).split(",")])
    buttons = re.findall(r"\(([^)]+)\)", line)
    A = np.zeros((len(b), len(buttons)), dtype=int)
    for j, grp in enumerate(buttons):
        A[[int(i) for i in grp.split(",")], j] = 1
    return A, b


def solve_ilp(A, b):
    c = np.ones(A.shape[1])
    res = milp(
        c=c,
        integrality=np.ones(A.shape[1]),
        bounds=Bounds(lb=0, ub=np.inf),
        constraints=LinearConstraint(A, b, b),
        options={"mip_rel_gap": 0.0},
    )
    return round(res.fun)


total = 0
with open("input.txt") as f:
    for line in f:
        if line.strip():
            A, b = parse(line)
            total += solve_ilp(A, b)
print(total)
