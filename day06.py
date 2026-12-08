# Day 6: Obscured Airfield

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

ans = 0
lights = {}
for line in data:
    id, connections = line.split('-')
    if id not in lights:
        lights[id] = set()
    if ',' in connections:
        values = connections.split(',')
        for v in values:
            lights[id].add(v)
            if v not in lights:
                lights[v] = set()
            lights[v].add(id)
    else:
        lights[id].add(connections)
        if connections not in lights:
            lights[connections] = set()
        lights[connections].add(id)

corners = []
for k, v in lights.items():
    if len(v) == 2:
        corners.append(k)


def find_corner(start, end):
    # BFS to find shortest path from start to end
    from collections import deque
    queue = deque([(start, 0)])
    visited = set()
    while queue:
        node, dist = queue.popleft()
        if node == end:
            return dist
        if node in visited:
            continue
        visited.add(node)
        for neighbor in lights[node]:
            if neighbor not in visited:
                queue.append((neighbor, dist + 1))
    return -1


extreme = 999999999999999999
center = ''
for light in lights:
    distance_to_corners = [-1, -1, -1, -1]
    # find shortest-path distance to each corner
    for i, corner in enumerate(corners):
        distance_to_corners[i] = find_corner(light, corner)
    # save the max
    max_distance = max(distance_to_corners)
    if max_distance < extreme:
        extreme = max_distance
        center = light
print(center, extreme)
