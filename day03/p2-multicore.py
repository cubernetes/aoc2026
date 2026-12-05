import os
import math
import multiprocessing as mp

def work(G, D, start, end, result):
 rD = range(D)
 count = 0
 for r in range(start, end):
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
 result.append(count)

if __name__ == '__main__':
 G = open(0).read().strip().splitlines()
 D = len(G)
 with mp.Manager() as manager:
  result = manager.list()
  procs = []
  P = os.cpu_count()
  for start, end in [(D * i // P, D * (i + 1) // P) for i in range(P)]:
   p = mp.Process(target=work, args=(G, D, start, end, result))
   p.start()
   procs.append(p)
  for p in procs:
   p.join()
  print(sum(result))
