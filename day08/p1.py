#!/usr/bin/env python3
seed,start,length=open(0).read().splitlines()
seed=seed[6:]
start=int(start[16:])
length=int(length[17:])
i=0
while len(seed)<start+length:
 seed+=seed[i:2*i+1][::-1]
 i+=1
print(seed[start-1:start-1+length])
