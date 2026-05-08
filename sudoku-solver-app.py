import numpy as np
import sudoku.io
import sudoku.solvers
import sudoku.puzzle

dataset_filepath = 'datasets/bryanpark/sudoku/versions/3/sudoku.csv'

quiz, solution = sudoku.io.load_random_sudoku(dataset_filepath)
# quiz, solution = sudoku.io.load_single_sudoku(dataset_filepath, puzzle_id=0)

# print(quiz)
# print(solution)

guess = np.zeros((9,9), np.int8)
# guess = np.random.randint(low=0, high=10, size=(9,9), dtype=np.int8)
guess[quiz > 0] = quiz[quiz > 0]

guess = guess.astype(dtype=np.dtype('U16'))
guess[quiz < 1] = sudoku.io.colors.blue + guess[quiz < 1] + sudoku.io.colors.white





# row of block, col of block, row of cells, col of cells
# grid = quiz.astype(dtype=np.dtype('U1'))
# print(tostring(grid))


# row of block, col of block, row of cells, col of cells
# guess = guess.reshape((3,3,3,3)).transpose((0,2,1,3))
print(tostring(guess))
# print(tostring(solution.astype(dtype=np.dtype('U16'))))

solver = sudoku.solvers.logical_solver(sudoku.puzzle.data(quiz, solution))

# solver.lock_number(0, 0, 0, 0, 5)

# print(solver.notation.transpose((0,2,1,3,4)).reshape((9,9,9)).astype(np.int8)[:,:,7])
# print(solver.notation.astype(np.int8)[0,0,0,1,:])

# a = np.ones((2,3,4,5,9), dtype=np.int8)
# print(np.count_nonzero(a, axis=4).shape)
# remaining_options = np.count_nonzero(a=solver.notation, axis=4)
# print(remaining_options.transpose((0,2,1,3)).reshape((9,9)))

solver.solve()

guess = solver.guess
is_valid = sudoku.solvers.is_valid_solution(guess)
print('Is the solution valid? ', is_valid)
print(tostring(guess.astype(dtype=np.dtype('U16'))))

# a = np.zeros((3,3,3,3,9), dtype=np.int8)
# for number in range(1,10):
#   a[:,:,:,:,number-1] = number

# for i in range(3):
#   for j in range(3):
#     for k in range(3):
#       a[i,j,k,k,:] = 0

# print(a.transpose((0,2,1,3,4)).reshape((9,9,9))[:,:,2])