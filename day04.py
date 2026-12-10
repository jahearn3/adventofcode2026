# Day 4: Perilous Pier

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

ans = 0

for line in data:
    for length in range(1, len(line) + 1):
        colors = {}
        conflict = False

        for idx, color in enumerate(line):
            if color == '?':
                continue
            position = idx % length
            if position in colors and colors[position] != color:
                conflict = True
                break
            colors[position] = color
        if not conflict:
            ans += length
            break

print(ans)

# Part 2
barcode = ''
for line in data:
    barcode += line

for length in range(1, len(barcode) + 1):
    colors = {}
    conflict = False

    for idx, color in enumerate(barcode):
        if color == '?':
            continue
        position = idx % length
        if position in colors and colors[position] != color:
            conflict = True
            break
        colors[position] = color
    if not conflict:
        print(length)
        break
