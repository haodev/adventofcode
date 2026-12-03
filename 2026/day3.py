# https://adventofcode.com/2026/day/3
# read the input as 2D array

from pathlib import Path

file_path = Path(__file__).parent / "inputs/day3_input.txt"
# file_path = Path(__file__).parent / "inputs/day3_input_test.txt"

with open(file_path, "r") as input_file:
    grid = [list(line) for line in input_file.read().splitlines()]
# print(grid)

# Part 1
# ct = 0
# s = len(grid)
# for i in range(s-1):
#     for j in range(s-1):
#         if grid[i][j] == '#':
#             max_n = min(s-i, s-j) # max side of the inner square
#             for n in range(1, max_n): # side at least 1!
#                 isSquare = True
#                 corners = [(0, n), (n, 0), (n, n)]
#                 for r, c in corners:
#                     if grid[i + r][j + c] != '#':
#                         isSquare = False
#                         break
#                 ct += 1 if isSquare else 0

# print(ct)

# Part 2 - generalized, includes rotation squares
ct = 0
s = len(grid)
for i in range(s-1):
    for j in range(s-1):
        if grid[i][j] == '#':
        # if grid[i][j] == '#' and i == 0 and j == 4:
            # max delta values archivable
            delta_i = s-i
            delta_j = s-j

            # to make sure the rotation starts at top left -> top right, instead of top left -> botton left
            if delta_i > 0 and delta_j >= 0:
                for di in range(1, delta_i):
                    for dj in range(0, delta_j):
                        if j+dj+di >= s or i-dj < 0:
                            continue

                        # if square is A -> B -> C -> D
                        # A -> B (di, dj) = grid[i+di][j+dj]
                        # B -> C (-dj, dx) = grid[i+di-dj][j+dj+di]
                        # C -> D (-di, -dj) = grid[i-dj][j+di]
                        corners = [grid[i+di][j+dj], grid[i+di-dj][j+dj+di], grid[i-dj][j+di]]
                        if any(corner != '#' for corner in corners):
                            continue

                        ct += 1

print(ct)