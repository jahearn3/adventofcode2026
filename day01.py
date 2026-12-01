# Day 1: Dusty Shed

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

counts = {}
three_most_common = {}
for line in data:
    if int(line) not in counts:
        counts[int(line)] = 1
    else:
        counts[int(line)] += 1
    if int(line) in three_most_common:
        three_most_common[int(line)] += 1
    elif len(three_most_common) < 3:
        three_most_common[int(line)] = counts[int(line)]
    else:
        for k in list(three_most_common.keys()):
            if counts[int(line)] > three_most_common[k]:
                del three_most_common[k]
                three_most_common[int(line)] = counts[int(line)]
                break

ans = 1
for k, v in three_most_common.items():
    ans *= k

print(ans)

# Part 2
counts = {}
three_least_common = {}
for line in data:
    if int(line) not in counts:
        counts[int(line)] = 1
    else:
        counts[int(line)] += 1
    if int(line) in three_least_common:
        three_least_common[int(line)] += 1
    elif len(three_least_common) < 3:
        three_least_common[int(line)] = counts[int(line)]
    else:
        for k in list(three_least_common.keys()):
            if counts[int(line)] < three_least_common[k]:
                del three_least_common[k]
                three_least_common[int(line)] = counts[int(line)]
                break

ans = 1
for k, v in three_least_common.items():
    ans *= k

print(ans)

sorted_counts = []
for k in sorted(counts, key=counts.get):
    sorted_counts.append((k, counts[k]))

ans = 1
for i in range(3):
    ans *= sorted_counts[i][0]
    print(sorted_counts[i][0])
print(ans)
