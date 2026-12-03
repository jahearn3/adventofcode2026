# Day 3: Foggy Forest

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

squares = set()
for i, row in enumerate(data):
    for j, char in enumerate(row):
        if char == '#':
            for k in range(1, len(row) - j):
                if (i + k < len(data)
                        and row[j + k] == '#'
                        and data[i + k][j] == '#'
                        and data[i + k][j + k] == '#'):
                    squares.add((i, j, k))

print(len(squares))

# Part 2
squares = set()
for i, row in enumerate(data):
    for j, char in enumerate(row):
        if char == '#':
            # grid-aligned squares
            for k in range(1, len(row) - j):
                if (i + k < len(data)
                        and row[j + k] == '#'
                        and data[i + k][j] == '#'
                        and data[i + k][j + k] == '#'):
                    squares.add((i, j, k))
            # rotated squares
            for m in range(1, len(data) - i):
                for n in range(1, len(row) - j):
                    if (i + m + n < len(data)
                            and data[i + m][j + n] == '#'
                            and data[i + n][j - m] == '#'
                            and data[i + m + n][j + n - m] == '#'
                            and j - m > -1):
                        squares.add((i, j, m, n))

print(len(squares))
