#! /usr/bin/env python3

from collections import deque

B = []
for b in input().split():
 B.append(b[1:-1])

seen = set()
screens = deque([(0,0)])
while screens:
 screen, d = screens.popleft()
 seen.add(screen)
 if d >= 3:
  continue
 for b in B:
  s = screen
  if b[0] == "*":
   s *= int(b[1:])
  elif b[0] == "/":
   s //= int(b[1:])
  elif b == "oct":
   s = int(oct(s)[2:])
  elif b == "bksp":
   s = int(f"0{s}"[:-1])
  elif b[1:3] == "->":
   s = int(str(s).replace(b[:1], b[3:]))
  else:
   s = int(str(s) + b)
  if s not in seen and len(str(s)) <= 4:
   screens.append((s, d + 1))
print(sum(seen))
