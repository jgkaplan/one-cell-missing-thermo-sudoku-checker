from z3 import *

SUDOKU_SIZE = 6

# 6x6 matrix of integer variables
X = [
    [Int("x_%s_%s" % (i + 1, j + 1)) for j in range(SUDOKU_SIZE)]
    for i in range(SUDOKU_SIZE)
]

# each cell contains a value in {0, ..., SUDOKU_SIZE}
cells_c = [
    And(0 <= X[i][j], X[i][j] <= SUDOKU_SIZE)
    for i in range(SUDOKU_SIZE)
    for j in range(SUDOKU_SIZE)
]

# only one 0 in the puzzle
at_most_one_zero = [
    AtMost(*[X[i][j] == 0 for i in range(SUDOKU_SIZE) for j in range(SUDOKU_SIZE)], 1)
]

# the row + col that contains the 0 should have every digit appear
every_digit_in_zero_row_col = [
    AtLeast(
        *(
            [X[i][2] == n for i in range(SUDOKU_SIZE)]
            + [X[3][i] == n for i in range(SUDOKU_SIZE)]
        ),
        1,
    )
    for n in range(SUDOKU_SIZE + 1)
]


# each row contains a digit at most once
rows_c = [Distinct(X[i]) for i in range(SUDOKU_SIZE)]

# each column contains a digit at most once
cols_c = [Distinct([X[i][j] for i in range(SUDOKU_SIZE)]) for j in range(SUDOKU_SIZE)]

# each 2x3 square contains a digit at most once
sq_c = [
    Distinct([X[2 * i0 + i][3 * j0 + j] for i in range(2) for j in range(3)])
    for i0 in range(3)
    for j0 in range(2)
]

sudoku_c = cells_c + rows_c + cols_c + sq_c


def thermo(*cells):
    rules = []
    for i in range(len(cells) - 2):
        rules.append(
            Or(cells[i] < cells[i + 1], And(cells[i + 1] == 0, cells[i] < cells[i + 2]))
        )
    rules.append(Or(cells[-2] < cells[-1], cells[-1] == 0))
    return rules


thermo_c = (
    thermo(X[4][1], X[3][2], X[2][3], X[1][4], X[0][5])
    + thermo(X[4][5], X[3][4], X[2][3], X[1][2], X[0][1])
    + thermo(X[4][3], X[3][2], X[2][1])
    # + thermo(X[1][0], X[0][0], X[1][1])
    # + thermo(X[0][0], X[1][1])
    # + thermo(X[4][4], X[3][3], X[2][2], X[1][1]) #doesn't work
)

# sudoku instance, we use '0' for empty cells
# instance = ((0,0,0,0,9,4,0,3,0),
#             (0,0,0,5,1,0,0,0,7),
#             (0,8,9,0,0,0,0,4,0),
#             (0,0,0,0,0,0,2,0,8),
#             (0,6,0,2,0,1,0,5,0),
#             (1,0,2,0,0,0,0,0,0),
#             (0,7,0,0,0,0,5,2,0),
#             (9,0,0,0,6,5,0,0,0),
#             (0,4,0,9,7,0,0,0,0))
instance = (
    (1, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0),
    (4, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0),
)

instance_c = [
    If(instance[i][j] == 0, True, X[i][j] == instance[i][j])
    for i in range(SUDOKU_SIZE)
    for j in range(SUDOKU_SIZE)
]

s = Solver()
# s.add(ncsudoku_c + instance_c)
# s.add(sudoku_c + at_most_one_zero + thermo_c + instance_c + every_digit_in_zero_row_col)
s.add(sudoku_c + at_most_one_zero + thermo_c + instance_c)
result = s.check()
tries = 0
# if s.check() == sat:
while result == sat and tries < 5:
    m = s.model()
    r = [[m.evaluate(X[i][j]) for j in range(SUDOKU_SIZE)] for i in range(SUDOKU_SIZE)]
    print_matrix(r)
    # check if multiple solutions by looking for a second one
    block = []
    # for var in m:
    #     # print(var, m[var])
    #     block.append(var != m[var])
    for i in range(SUDOKU_SIZE):
        for j in range(SUDOKU_SIZE):
            block.append(X[i][j] != m.evaluate(X[i][j]))
    s.add(Or(*block))
    tries += 1
    result = s.check()
    # if s.check() == sat:
    #     m = s.model()
    #     print_matrix(
    #         [
    #             [m.evaluate(X[i][j]) for j in range(SUDOKU_SIZE)]
    #             for i in range(SUDOKU_SIZE)
    #         ]
    #     )
    #     print("Multiple solutions")
    # else:
    #     print("Only one solution")

if tries == 0:
    print("No solution")
elif tries == 1:
    print("Found 1 solution")
else:
    print("Multiple solutions")
