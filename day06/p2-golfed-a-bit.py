from collections import defaultdict
C={}
for line in open(0).read().splitlines():
 l,rs=line.split("-")
 l=int(l)
 rs=rs.split(",")
 rs=set(map(int,rs))
 if l not in C:
  C[l]=set()
 C[l] |= rs
 for r in rs:
  if r not in C:
   C[r]=set()
  C[r].add(l)
def relgrd(C):
 def updG(G,r,i,C,first_line=False):
  G[r][i+1]=[n for n in C[G[r][i]]if((n!=G[r][i-1]and len(C[n])<4)if first_line else(n!=G[r-1][i]and G[r-1][i+1]in C[n]))][0]
 r=0
 G=defaultdict(dict)
 G[r][0],(G[r][1],bot)=[kv for kv in C.items() if len(kv[1])==2][1]
 prv=G[r][0]
 i=1
 while len(C[G[r][i]])==3:
  updG(G,r,i,C,True)
  i+=1
 r=1
 while len(C[bot])!=2:
  neighs=C[bot]-{prv}
  G[r][0]=prv=bot
  G[r][1]=[n for n in neighs if len(C[n])==4][0]
  bot=(neighs-{G[r][1]}).pop()
  i=1
  while len(C[G[r][i]]-{G[r-1][i]})==3:
   updG(G,r,i,C)
   i+=1
  r+=1
 G[r][0]=bot
 G[r][1]=(C[G[r][0]]-{prv}).pop()
 i=1
 while len(C[G[r][i]])==3:
  updG(G,r,i,C)
  i+=1
 return dict(G)
def p(G):
 bG=[]
 i=0
 while i in G:
  bG.append([])
  j=0
  while j in G[i]:
   bG[-1].append(G[i][j])
   j+=1
  i+=1
 for r in bG:
  for c in r:
   print(end=f"{c}\t")
  print()
G=relgrd(C)
rG={}
for x,ys in G.items():
 for y,id in ys.items():
  rG[id]=(x,y)
cds1=rG[1]
cds2=rG[2]
ccds1=(47,30)
ccds2=(29,59)
def cds(light_id):
 cds=rG[light_id]
 dx=cds1[0]-cds2[0]
 dy=cds1[1]-cds2[1]
 cdx=ccds1[0]-ccds2[0]
 cdy=ccds1[1]-ccds2[1]
 if dx==cdx:
  if dy==cdy:
   ccds=cds
  else:
   ccds=(cds[0],-cds[1])
 elif dx==-cdx:
  if dy==cdy:
   ccds=(-cds[0],cds[1])
  else:
   ccds=(-cds[0],-cds[1])
 elif dx==-cdy:
  if dy==cdx:
   ccds=(-cds[1],cds[0])
  else:
   ccds=(-cds[1],-cds[0])
 elif dx==cdy:
  if dy==-cdx:
   ccds=(cds[1],-cds[0])
  else:
   ccds=(cds[1],cds[0])
 return ccds
x,y=cds(1)
dx,dy=ccds1[0]-x,ccds1[1]-y
def realcds(light_id):
 x,y=cds(light_id)
 return x+dx,y+dy
print(",".join(map(str,realcds(2026))))
