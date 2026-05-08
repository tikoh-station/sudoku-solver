import numpy as np

def is_guess_complete(guess):
  unsolved_digits = (guess < 1)
  return not unsolved_digits.any()

def is_valid_solution(guess, solution=None):
  if solution is not None:
    # check if guess matches solution
    if not np.array_equal(solution, guess):
      return False
    else:
      return True

  # check if guess is not missing any cells
  if not is_guess_complete(guess):
    return False

  # reshape and transpose to get the 3x3 blocks in order
  # grid[block_row][block_col][cell_row][cell_col]
  grid = guess.reshape((3,3,3,3)).transpose((0,2,1,3))

  # check if all digits 1-9 appear exactly once
  # in each row, column, and 3x3 square

  # check rows
  for block_row in range(3):
    for cell_row in range(3):
      digits = np.unique(grid[block_row,:,cell_row,:])
      if digits.size != 9:
        return False

  # check cols
  for block_col in range(3):
    for cell_col in range(3):
      digits = np.unique(grid[:,block_col,:,cell_col])
      if digits.size != 9:
        return False

  # check 3x3 blocks
  for block_row in range(3):
    for block_col in range(3):
      digits = np.unique(grid[block_row,block_col,:,:])
      if digits.size != 9:
        return False

  return True



class logical_solver:

  def __init__(self, puzzle):
    self.puzzle = puzzle
    self.guess = np.zeros((9,9), np.int8)
    
    # notation[block_row, block_col, cell_row, cell_col, digit-1]
    self.notation = np.full(shape=(3,3,3,3,9), fill_value=True, dtype=bool)
    # initialize notation based on quiz
    for block_row in range(3):
      for block_col in range(3):
        for cell_row in range(3):
          for cell_col in range(3):
            row = 3 * block_row + cell_row
            col = 3 * block_col + cell_col
            digit = self.puzzle.quiz[row, col]
            if digit != 0:
              self.lock_digit(block_row, block_col, cell_row, cell_col, digit)


  def solve(self):

    max_iterations = 100
    is_progress = True
    for iteration in range(max_iterations):
      print('iteration: ', iteration)

      is_progress = False

      # basic elimination - if a cell has only one possible digit, lock it in
      number_of_candidates = np.count_nonzero(a=self.notation, axis=4)
      for block_row in range(3):
        for block_col in range(3):
          for cell_row in range(3):
            for cell_col in range(3):
              if number_of_candidates[block_row, block_col, cell_row, cell_col] == 1:
                digit = np.arange(1,10)[self.notation[block_row,block_col,cell_row,cell_col]][0]
                self.lock_digit(block_row, block_col, cell_row, cell_col, digit)
                is_progress = True

      if not is_progress:
        print('No progress made, stopping solver.')
        break

      # # hidden singles - if a number can only go in one cell in a row/col/block, lock it in
      # for number in range(1,10):
      #   for block_row in range(3):
      #     for block_col in range(3):
      #     for crow in range(3):
      #       for ccol in range(3):

      #         possible_numbers = np.where(self.notation[block_row,block_col,cell_row,cell_col,:])[0] + 1
      #         if possible_numbers.size == 1:
      #           number = possible_numbers[0]
      #           self.lock_number(block_row, block_col, cell_row, cell_col, digit)
      #           is_progress = True


  def lock_digit(self, block_row, block_col, cell_row, cell_col, digit):
    # mark digit as used in row
    self.notation[block_row,:,cell_row,:,digit-1] = False
    # mark digit as used in col
    self.notation[:,block_col,:,cell_col,digit-1] = False
    # mark digit as used in square
    self.notation[block_row,block_col,:,:,digit-1] = False
    # mark cell as filled
    self.notation[block_row,block_col,cell_row,cell_col,:] = False

    # set digit in guess
    row = block_row * 3 + cell_row
    col = block_col * 3 + cell_col
    self.guess[row, col] = digit