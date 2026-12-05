#! /usr/bin/env python3

barcode = open(0).read().replace("\n", "")
for l in range(len(barcode)):
 l+=1
 for off in range(l):
  if len(set(barcode[off::l]).difference({"?"})) > 1:
   break
 else:
  break
print(l)
