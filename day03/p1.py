#! /usr/bin/env python3
            
G = open(0).read().strip().splitlines()
D = len(G)
count = 0
for r in range(D):
    for c in range(D):
        for width in range(1, D - max(r, c)):
            if G[r        ][c        ] == '#' and \
               G[r        ][c + width] == '#' and \
               G[r + width][c        ] == '#' and \
               G[r + width][c + width] == '#':
                   count += 1
print(count)
