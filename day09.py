# Day 9: Peaceful Parlor

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

ans = 0

base_print_times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

connections = {
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"down", "right"},
    "7": {"down", "left"},
    "L": {"up", "right"},
    "J": {"up", "left"},
}

directions = [
    # direction, opposite direction, change in x, change in y
    ("up", "down", 0, -1),
    ("down", "up", 0, 1),
    ("left", "right", -1, 0),
    ("right", "left", 1, 0),
]


def possible_shapes(grid, x, y):
    possible = []

    for candidate in connections:
        valid = True

        for direction, opposite, dx, dy in directions:
            nx, ny = x + dx, y + dy
            connects = direction in connections[candidate]

            if not (0 <= ny < len(grid) and 0 <= nx < len(grid[ny])):
                if connects:  # Can't connect off the board.
                    valid = False
                    break
            else:
                neighbor = grid[ny][nx]

                if neighbor == "#" and connects:
                    valid = False
                    break

                if neighbor in connections:
                    neighbor_connects = opposite in connections[neighbor]
                    if connects != neighbor_connects:
                        valid = False
                        break

        if valid:
            possible.append(candidate)

    return possible


grid = [['' for _ in line] for line in data]
queue = []
for i, line in enumerate(data):
    for j, char in enumerate(line):
        if char in ['#', '|', '-', 'F', '7', 'L', 'J']:
            grid[i][j] = char
            continue
        # Corners
        if i == 0 and j == 0:
            grid[i][j] = 'F'
        elif i == 0 and j == len(line) - 1:
            grid[i][j] = '7'
        elif i == len(data) - 1 and j == 0:
            grid[i][j] = 'L'
        elif i == len(data) - 1 and j == len(line) - 1:
            grid[i][j] = 'J'
        else:
            grid[i][j] = char
            queue.append((j, i))
            grid[i][j] = '.'

# deduce
# after deducing one char, add all adjacent chars to a queue
while queue:
    x, y = queue.pop(0)
    char = grid[y][x]

    if char == '.':
        possible = possible_shapes(grid, x, y)
        if len(possible) == 1:
            grid[y][x] = possible[0]

            for _, _, dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= ny < len(grid) and 0 <= nx < len(grid[ny]):
                    if grid[ny][nx] == ".":
                        queue.append((nx, ny))

# count
for i, line in enumerate(grid):
    for j, char in enumerate(line):
        if char == '#':
            continue
        if char in ['|', '-', 'F', '7', 'L', 'J']:
            position_factor = (1 + i + (j * 1000))
            ans += base_print_times[char] * position_factor

print(ans)

# Part 2


def deduce(grid, queue):
    while queue:
        x, y = queue.pop(0)
        char = grid[y][x]

        if char == '.':
            possible = possible_shapes(grid, x, y)
            if not possible:
                return None
            if len(possible) == 1:
                grid[y][x] = possible[0]

                for _, _, dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if 0 <= ny < len(grid) and 0 <= nx < len(grid[ny]):
                        if grid[ny][nx] == ".":
                            queue.append((nx, ny))
    return grid


def is_single_loop(grid):
    tiles = {
        (x, y)
        for y, row in enumerate(grid)
        for x, char in enumerate(row)
        if char in connections
    }
    if not tiles:
        return False

    # check every trace agrees with its neighbors and board edges
    for x, y in tiles:
        if grid[y][x] not in possible_shapes(grid, x, y):
            return False

    visited = set()
    # walk the circuit starting from whichever first tile
    stack = [next(iter(tiles))]

    while stack:
        x, y = stack.pop()
        if (x, y) in visited:
            continue
        visited.add((x, y))
        for direction, _, dx, dy in directions:
            if direction in connections[grid[y][x]]:
                stack.append((x + dx, y + dy))

    return visited == tiles


def solve(grid):
    queue = [
        (x, y)
        for y, row in enumerate(grid)
        for x, char in enumerate(row)
        if char == '.'
    ]

    if deduce(grid, queue) is None:
        return None

    if has_premature_loop(grid):
        return None

    remaining = [
        (possible_shapes(grid, x, y), x, y)
        for y, row in enumerate(grid)
        for x, char in enumerate(row)
        if char == '.'
    ]

    if not remaining:
        return grid if is_single_loop(grid) else None

    # choose the item with the fewest possibilities
    possible, x, y = min(remaining, key=lambda item: len(item[0]))

    for shape in possible:
        # row[:] creates a shallow copy of the whole row
        trial = [row[:] for row in grid]
        trial[y][x] = shape
        result = solve(trial)
        if result is not None:
            return result

    return None


def has_premature_loop(grid):
    traces = {
        (x, y)
        for y, row in enumerate(grid)
        for x, char in enumerate(row)
        if char in connections
    }
    total_tiles = sum(char != "#" for row in grid for char in row)
    visited = set()

    for start in traces:
        if start in visited:
            continue

        stack = [start]
        component = set()
        closed = True

        while stack:
            x, y = stack.pop()
            if (x, y) in component:
                continue
            component.add((x, y))
            visited.add((x, y))

            for direction, opposite, dx, dy in directions:
                if direction not in connections[grid[y][x]]:
                    continue

                neighbor = (x + dx, y + dy)
                if (
                    neighbor in traces
                    and opposite in connections[grid[y + dy][x + dx]]
                ):
                    stack.append(neighbor)
                else:
                    closed = False

        if closed and len(component) < total_tiles:
            return True

    return False


# row[:] creates a shallow copy of the whole row
solved = solve([row[:] for row in grid])
if solved is None:
    raise ValueError('No single-loop solution found')
grid = solved

ans = 0
for i, line in enumerate(grid):
    for j, char in enumerate(line):
        if char == '#':
            continue
        if char in ['|', '-', 'F', '7', 'L', 'J']:
            position_factor = (1 + i + (j * 1000))
            ans += base_print_times[char] * position_factor

print(ans)
