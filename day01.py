# Day 1: Dusty Shed

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

counts = {}
for line in data:
    if int(line) not in counts:
        counts[int(line)] = 1
    else:
        counts[int(line)] += 1

sorted_counts = []
for k in sorted(counts, key=counts.get):
    sorted_counts.append((k, counts[k]))

# Part 1
ans = 1
for i in range(3):
    ans *= sorted_counts[-i-1][0]
print(ans)

# Part 2
ans = 1
for i in range(3):
    ans *= sorted_counts[i][0]
print(ans)
