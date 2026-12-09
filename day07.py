# Day 7: Lava Flows

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

known = {}
unknown = {}
for line in data:
    location, description = line.split(' is ')
    if 'at' in description:
        x, y = description.strip('at ').split(',')
        known[location] = (int(x), int(y))
    elif ' from ' in description:
        position, reference = description.split(' from ')
        dx, dy = position.split(',')
        if reference in known:
            x, y = known[reference]
            known[location] = (x + int(dx), y + int(dy))
        else:
            unknown[location] = [reference, int(dx), int(dy)]
    elif 'between ' in description:
        references = description.strip('between ').split(' and ')
        if references[0] in known and references[1] in known:
            x0, y0 = known[references[0]]
            x1, y1 = known[references[1]]
            known[location] = ((x0 + x1) // 2, (y0 + y1) // 2)
        else:
            unknown[location] = references

# print('known')
# print(known)

# print('unknown')
# print(unknown)

stack = []
queue = ['SHOVEL']
while queue:
    item = queue.pop(0)
    prerequisites = unknown[item]
    stack.append(item)
    for p in prerequisites:
        if p in unknown:
            queue.append(p)

# print('stack')
# print(stack)

while stack:
    item = stack.pop()
    info = unknown[item]
    # print('item', item)
    # print('info', info)
    if len(info) == 2:
        # between
        if info[0] in known and info[1] in known:
            x0, y0 = known[info[0]]
            x1, y1 = known[info[1]]
            known[item] = ((x0 + x1) // 2, (y0 + y1) // 2)
        # else:
            # print('not enough information')
    elif len(info) == 3:
        # from
        reference = info[0]
        dx, dy = info[1], info[2]
        if reference in known:
            x, y = known[reference]
            known[item] = (x + int(dx), y + int(dy))
            # print('known')
            # print(known)
        # else:
        #     print('not enough information to solve')
    # else:
    #     print('error')

if 'SHOVEL' in known:
    print('SHOVEL', known['SHOVEL'])
else:
    print('SHOVEL not found')

# Part 2
stack = []
queue = ['X']
while queue:
    item = queue.pop(0)
    prerequisites = unknown[item]
    stack.append(item)
    for p in prerequisites:
        if p in unknown:
            queue.append(p)

while stack:
    item = stack.pop()
    info = unknown[item]
    # print('item', item)
    # print('info', info)
    if len(info) == 2:
        # between
        if info[0] in known and info[1] in known:
            x0, y0 = known[info[0]]
            x1, y1 = known[info[1]]
            known[item] = ((x0 + x1) // 2, (y0 + y1) // 2)
        # else:
            # print('not enough information')
    elif len(info) == 3:
        # from
        reference = info[0]
        dx, dy = info[1], info[2]
        if reference in known:
            x, y = known[reference]
            known[item] = (x + int(dx), y + int(dy))
            # print('known')
            # print(known)
        # else:
        #     print('not enough information to solve')
    # else:
    #     print('error')

if 'X' in known:
    print('X', known['X'])
else:
    print('X not found')
