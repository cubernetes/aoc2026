G = open(0).read().strip().splitlines()
D = len(G)
count = 0
rD = range(D)
for r in rD:
 for c in rD:
  for w in range(1, D - max(r, c)):
   for rot in range(min(c + 1, D - r - w)):
    for dwr, drotc in ((0, 0), (w, -rot)):
     for dwc, drotr in ((0, 0), (w, rot)):
      if G[r + dwr + drotr][c + dwc + drotc] != '#':
       break
     else:
      continue
     break
    else:
     count += 1
print(count)
