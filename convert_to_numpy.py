import sys
import numpy as np

# quizzes = np.zeros((1000000, 81), np.int32)
# solutions = np.zeros((1000000, 81), np.int32)
# for i, line in enumerate(open('datasets/bryanpark/sudoku/versions/3/sudoku.csv', 'r').read().splitlines()[1:]):
#     quiz, solution = line.split(",")
#     for j, q_s in enumerate(zip(quiz, solution)):
#         q, s = q_s
#         quizzes[i, j] = q
#         solutions[i, j] = s
# quizzes = quizzes.reshape((-1, 9, 9))
# solutions = solutions.reshape((-1, 9, 9))

# print('quizzes shape:', quizzes.shape)
# print('solutions shape:', solutions.shape)

# print(quizzes[0])
# print(solutions[0])

dataset_filepath = 'datasets/bryanpark/sudoku/versions/3/sudoku.csv'
number_of_puzzles = 1000000

line = ''
with open(dataset_filepath, 'r') as file:
  # puzzle_id = np.random.randint(0, number_of_puzzles)
  puzzle_id = 0

  # skip header and all puzzles before the selected one
  for i in range(puzzle_id + 1):
    file.readline()
  
  line = file.readline()
  quiz, solution = line.strip().split(",")

if line == '':
  print('No line read from the file.')
  sys.exit(1)

print('quiz:', quiz)
print('solution:', solution)

# for i, line in enumerate(open(dataset_filepath, 'r').read().splitlines()[1:]):
#   quiz, solution = line.split(",")
#   print('quiz:', quiz)
#   print('solution:', solution)