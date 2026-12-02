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
print(r, o, y, g, b, v)
ans = 0
ans += r * 6
if o > 0:
    ans += (o - 1) * 6
if y > 0:
    ans += (y - 1) * 6
if g > 0:
    ans += (g - 1) * 6
if b > 0:
    ans += (b - 1) * 6
if v > 0:
    ans += (v - 1) * 6
ans += 19
print(ans)
