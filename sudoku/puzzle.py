import numpy as np

class data:
  def __init__(self, quiz, solution):
    self.quiz = quiz
    self.solution = solution

def sudoku_to_block_view(sudoku):
  # reshape and transpose to get the 3x3 blocks in order
  # sudoku_view[block_row][block_col][cell_row][cell_col]
  return sudoku.reshape((3,3,3,3)).transpose((0,2,1,3))