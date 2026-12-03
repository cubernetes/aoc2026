G = open(0).read().strip().splitlines()
D = len(G)
count = 0
rD = range(D)
for r in rD:
 for c in rD:
  for w in range(1, D - max(r, c)):
    for dwr in (0, w):
     for dwc in (0, w):
      if G[r + dwr][c + dwc] != '#':
       break
     else:
      continue
     break
    else:
     count += 1
print(count)
