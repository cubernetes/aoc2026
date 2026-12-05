#! /usr/bin/env python3

import re

def gen_pats(parts, pref = ""):
 if len(parts) == 1:
  yield pref + parts[0]
  return
 for color in "roygbv":
  yield from gen_pats(parts[1:], pref + parts[0] + color)

total = 0
for b in open(0):
 b = b.strip()
 P = re.compile(b.replace("?", "."))
 for i in range(1, len(b) + 1):
  pref = b[:i]
  f = len(b) // i + 1
  for pat in gen_pats(pref.split("?")):
   if m := P.match(pat * f):
    total += i
    break
  else:
   continue
  break
print(total)
