#!/usr/bin/env python3
C = {}
for line in open(0).read().splitlines():
    left, rights = line.split("-")
    left = int(left)
    rights = rights.split(",")
    rights = list(map(int, rights))
    if left not in C:
        C[left] = []
    C[left].extend(rights)
    for right in rights:
        if right not in C:
            C[right] = []
        C[right].append(left)

def get_border(C):
    border = []
    for left, rights in C.items():
        if len(rights) < 4:
            border.append(left)
    return border

def remove_one_layer(C):
    for to_be_removed in get_border(C):
        for left in C:
            rights = C[left]
            if to_be_removed in rights:
                C[left].remove(to_be_removed)
        del C[to_be_removed]

while len(C) > 1:
    remove_one_layer(C)
print(next(iter(C.keys())))
