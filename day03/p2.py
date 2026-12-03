#! /usr/bin/env python3
            
G = open(0).read().strip().splitlines()
D = len(G)
count = 0
for r in range(D):
    for c in range(D):
        for width in range(1, D - max(r, c)):
            for rot in range(min(c + 1, D - r, D - r - width)):
                if G[r              ][c              ] == '#' and \
                   G[r         + rot][c + width      ] == '#' and \
                   G[r + width      ][c         - rot] == '#' and \
                   G[r + width + rot][c + width - rot] == '#':
                       count += 1
print(count)
