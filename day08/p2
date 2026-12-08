#!/usr/bin/env python3
seed,start,length=open(0).read().splitlines()
seed=seed[6:]
start=int(start[16:])+int(1e14)
length=int(length[17:])
def triang_base(n):
 return int((n*2)**.5+.5)
def triang(n):
 n=triang_base(n)
 return n*(n+1)//2
def map_to_seed(n):
 n-=len(seed)
 n=triang_base(n)+triang(n)-n
 return map_to_seed(n)if n-1>=len(seed)else n
for i in range(length):
 print(end=f"{seed[map_to_seed(start+i)-1]}")
print()
