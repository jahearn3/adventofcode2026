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
            # print(j, i)
            for k in range(1, len(row) - j):
                # print(k)
                if (i + k < len(data)
                        and row[j + k] == '#'
                        and data[i + k][j] == '#'
                        and data[i + k][j + k] == '#'):
                    squares.add((i, j, k))
                    # print('added')

print(len(squares))
# print(squares)
