# Day 9: Peaceful Parlor

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
# data = ld.load_data(f"input{day}.txt")

ans = 0

base_print_times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

new_data = []
# deduce - while loop?
# after deducing one char, add all adjacent chars to a queue
for i, line in enumerate(data):
    new_line = ''
    for j, char in enumerate(line):
        if char in ['#', '|', '-', 'F', '7', 'L', 'J']:
            new_line += char
            continue
        if i == 0 and j == 0:
            new_line += 'F'
        elif i == 0 and j == len(line) - 1:
            new_line += '7'
        elif i == len(data) - 1 and j == 0:
            new_line += 'L'
        elif i == len(data) - 1 and j == len(line) - 1:
            new_line += 'J'
        # elif 
        
        else:
            new_line += char
    new_data.append(new_line)
# count
data = new_data
for i, line in enumerate(data):
    for j, char in enumerate(line):
        if char == '#':
            continue
        if char in ['|', '-', 'F', '7', 'L', 'J']:
            position_factor = (1 + i + (j * 1000))
            ans += base_print_times[char] * position_factor

print(ans)
