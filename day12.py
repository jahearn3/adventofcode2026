# Day 12: Unfathomable Workshop

import load_data as ld
import os
import re

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
# data = ld.load_data(f"input{day}.txt")

rooms = {}
k = None
recursive = None
mundane = None
for line in data:
    if len(line) == 0:
        continue
    if 'Room' in line:
        if k is not None:
            if recursive is not None:
                rooms[k]['recursive'] = recursive
            if mundane is not None:
                rooms[k]['mundane'] = mundane
        k = re.search(r'\"(.*?)\"', line)[1]
        rooms[k] = {}
        recursive = []
        mundane = []
    elif line.isalnum():
        recursive.append(line)
    elif '#' in line or '.' in line:
        mundane.append(line)

rooms[k]['recursive'] = recursive
rooms[k]['mundane'] = mundane

print(rooms)

grid = [['']]
recursive_expansions = 1  # 8 for actual attempt
for line in rooms['T']['recursive']:
    for char in line:
        for row in rooms[char]['mundane']:
            grid += [list(row)]
