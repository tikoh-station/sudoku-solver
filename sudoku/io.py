import sys, os
import numpy as np
import kagglehub
from puzzle import sudoku_to_block_view


def download_dataset():

  # Set KAGGLEHUB_CACHE variable to the path where dataset will be downloaded
  os.environ["KAGGLEHUB_CACHE"] = os.environ["PWD"]

  # Download latest version
  # 1 million sudoku games "bryanpark/sudoku"
  # 9 million sudoku games "rohanrao/sudoku"
  dataset_filepath = kagglehub.dataset_download("bryanpark/sudoku")
  return dataset_filepath



def load_random_sudoku(dataset_filepath):

  number_of_puzzles = 1000000
  puzzle_id = np.random.randint(0, number_of_puzzles)
  return load_single_sudoku(dataset_filepath, puzzle_id)



def load_single_sudoku(dataset_filepath, puzzle_id):

  with open(dataset_filepath, 'r') as file:
    # skip header and all puzzles before the selected one
    for i in range(puzzle_id + 1):
      file.readline()

    line = file.readline()
    quiz_str, solution_str = line.strip().split(",")

    quiz = load_sudoku_from_str(quiz_str)
    solution = load_sudoku_from_str(solution_str)
    return quiz, solution

  print('Error: No line read from the file.')
  sys.exit(1)



def load_sudoku_from_str(sudoku_str):
  digit_list = np.array(list(sudoku_str), dtype=np.int8)
  if digit_list.size != 81:
    print('Error: Sudoku string does not have 81 digits.')
    sys.exit(1)
  return digit_list.reshape((9,9))



def format_sudoku_grid(sudoku_chars):

  if sudoku_chars is None:
    return 'Error: No sudoku to display.'
  elif sudoku_chars.shape != (9,9):
    return 'Error: Sudoku shape is not (9,9).'
  elif sudoku_chars.dtype != np.dtype('U16'):
    return 'Error: input dtype is not U16.'

  block_view = sudoku_to_block_view(sudoku_chars)

  block_row_str = []
  for block_row in range(3):
    row_str = []
    for cell_row in range(3):
      cell_row_str = []
      for block_col in range(3):
        cell_row_str.append(" ".join(block_view[block_row][block_col][cell_row][:]))
      row_str.append(" | ".join(cell_row_str))
    block_row_str.append(" |\n| ".join(row_str))

  grid_top_str = "+-------+-------+-------+\n| "
  grid_bottom_str = " |\n+-------+-------+-------+"
  grid_body_str = " |\n+-------+-------+-------+\n| ".join(block_row_str)

  sudoku_str = grid_top_str + grid_body_str + grid_bottom_str
  sudoku_str = sudoku_str.replace('0', ' ')
  return sudoku_str



class colors:
  white = '\033[97m'
  purple = '\033[95m'
  blue = '\033[94m'
  cyan = '\033[96m'
  green = '\033[92m'
  orange = '\033[93m'
  red = '\033[91m'
  bold = '\033[1m'