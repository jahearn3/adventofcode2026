# Day 10: Icy Expanse

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
# data = ld.load_data(f"input{day}.txt")

robots = {}
shelters = {}
regions = {}
region = []
r = 0
s = 0
reg = 0
for i, line in enumerate(data):
    if len(line) == 0:
        regions[reg] = {
            'map': region,
            'robots': robots,
            'shelters': shelters
        }
        region = []
        robots = {}
        shelters = {}
        reg += 1
    else:
        region.append(line)
        for j, char in enumerate(line):
            if char == '@':
                robots[r] = [j, i]
                r += 1
            elif char == 'S':
                shelters[s] = [j, i]
                s += 1
# Add the last region if the file doesn't end with a blank line
if region:
    regions[reg] = {
        'map': region,
        'robots': robots,
        'shelters': shelters
    }


def solve(region):
    # Find shortest collective path that pairs each robot with a shelter
    return


ans = 1
for region in regions:
    n = solve(region)
    ans *= n

print(ans)
