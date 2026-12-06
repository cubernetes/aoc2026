#! /usr/bin/env python3

from collections import defaultdict

C = {}
for line in open(0).read().splitlines():
    left, rights = line.split("-")
    left = int(left)
    rights = rights.split(",")
    rights = set(map(int, rights))
    if left not in C:
        C[left] = set()
    C[left] |= rights
    for right in rights:
        if right not in C:
            C[right] = set()
        C[right].add(left)

def build_relative_grid(C):
    def update_grid_cell(grid, r, i, C, first_line=False):
        grid[r][i+1] = [n for n in C[grid[r][i]] if (
            (n != grid[r][i-1] and len(C[n]) < 4) if first_line else
            (n != grid[r-1][i] and grid[r-1][i+1] in C[n]))
        ][0]

    # Line 1
    r = 0
    grid = defaultdict(dict)
    grid[r][0], (grid[r][1], bottom_edge) = [kv for kv in C.items() if len(kv[1]) == 2][1]
    previous_edge = grid[r][0]
    i = 1
    while len(C[grid[r][i]]) == 3:
        update_grid_cell(grid, r, i, C, True)
        i += 1

    # Line 2..n-1
    r = 1
    while len(C[bottom_edge]) != 2:
        neighs = C[bottom_edge]-{previous_edge}
        grid[r][0] = previous_edge = bottom_edge
        grid[r][1] = [n for n in neighs if len(C[n]) == 4][0]
        bottom_edge = (neighs-{grid[r][1]}).pop()
        i = 1
        while len(C[grid[r][i]]-{grid[r-1][i]}) == 3:
            update_grid_cell(grid, r, i, C)
            i += 1
        r += 1

    # Line n
    grid[r][0] = bottom_edge
    grid[r][1] = (C[grid[r][0]]-{previous_edge}).pop()
    i = 1
    while len(C[grid[r][i]]) == 3:
        update_grid_cell(grid, r, i, C)
        i += 1
    return dict(grid)

def print_grid(grid):
    better_grid = []
    i = 0
    while i in grid:
        better_grid.append([])
        j = 0
        while j in grid[i]:
            better_grid[-1].append(grid[i][j])
            j += 1
        i += 1
    for r in better_grid:
        for c in r:
            print(end=f"{c}\t")
        print()

grid = build_relative_grid(C)

reverse_grid = {}
for x, ys in grid.items():
    for y, id in ys.items():
        reverse_grid[id] = (x, y)

coords1 = reverse_grid[1]
coords2 = reverse_grid[2]
#coords3 = reverse_grid[3] # not needed

correct_coords1 = (47,30)
correct_coords2 = (29,59)
#correct_cords3 = (56,35) # not needed

def get_correct_but_not_yet_translated_coords(light_id):
    coords = reverse_grid[light_id]

    dx = coords1[0] - coords2[0]
    dy = coords1[1] - coords2[1]

    correct_dx = correct_coords1[0] - correct_coords2[0]
    correct_dy = correct_coords1[1] - correct_coords2[1]

    # Figure out coordinate transformation (naively. too lazy to think about the smart way (complex numbers? linear algebar?)
    if dx == correct_dx: # x the same
        # no rotation
        if dy == correct_dy: # y the same
            # no mirroring, we got lucky with the corner and the choice of the "top" (y == 0) line
            correct_coords = coords
        else:
            # mirrored along horizontal axis
            correct_coords = (coords[0], -coords[1])
    elif dx == -correct_dx: # x mirrored
        if dy == correct_dy: # y the same
            # mirrored along vertical axis
            correct_coords = (-coords[0], coords[1])
        else:
            # rotated 180 degrees
            correct_coords = (-coords[0], -coords[1])
    elif dx == -correct_dy: # rotated clockwise 90 degrees
        if dy == correct_dx:
            # not mirrored
            correct_coords = (-coords[1], coords[0])
        else:
            # mirrored along vertical axis after rotation
            correct_coords = (-coords[1], -coords[0])
    elif dx == correct_dy: # rotated anticlockwise 90 degrees
        if dy == -correct_dx:
            # not mirrored
            correct_coords = (coords[1], -coords[0])
        else:
            # mirrored along vertical axis after rotation
            correct_coords = (coords[1], coords[0])
    return correct_coords

x, y = get_correct_but_not_yet_translated_coords(1)
dx, dy = correct_coords1[0] - x, correct_coords1[1] - y

def get_real_coords(light_id):
    x, y = get_correct_but_not_yet_translated_coords(light_id)
    return x + dx, y + dy

print(",".join(map(str,get_real_coords(2026))))
