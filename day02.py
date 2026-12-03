# Day 2: Fulminating Farmland

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")[0]
data = ld.load_data(f"input{day}.txt")[0]

pattern = ['r', 'o', 'y', 'g', 'b', 'v']
ans = 0
next_idx = 0
for char in data:
    step = 0
    if pattern[next_idx] == char:
        step = 6
    else:
        while pattern[(next_idx + step) % len(pattern)] != char:
            step += 1
            if step > 6:
                print('Error')
                break
    next_idx = (next_idx + step) % len(pattern)
    # print(step)
    ans += step

print(ans)

# Part 2
r = data.count('r')
o = data.count('o')
y = data.count('y')
g = data.count('g')
b = data.count('b')
v = data.count('v')
colors = [r, v, b, g, y, o]
ans = 0
jump = 5
for i, c in enumerate(colors):
    if c > 0:
        if i == 0:
            ans += c * 6
        else:
            ans += (c - 1) * 6
    else:
        jump -= 1
    if i < len(colors) - 1 and c > 0:
        ans += jump
        jump = 5

print(ans)
