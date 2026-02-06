N=int(input())
textin=input()
l=[]
for i in range(N):
  l.append(textin[i])
lrev=list(reversed(l))
lsubs=[]
lrevsubs=[]
for i in range(N):
  for j in range(i+1,N):
    lsubs.append(l[i:j+1])
for i in range(N):
  for j in range(i+1,N):
    lrevsubs.append(lrev[i:j+1])

subpali=[]
for sub in lsubs:
  if sub in lrevsubs:
    subpali.append(sub)
maxsubpalilen=0;
if len(subpali)==0:
  print("0")
else:
  for sub in subpali:
    if len(sub)>maxsubpalilen:
      maxsubpalilen=len(sub)
      lmaxsubpali=sub
  maxsubpali=lmaxsubpali[0]
  for i in range(1,len(lmaxsubpali)):
    maxsubpali=maxsubpali+lmaxsubpali[i]
  print(maxsubpalilen,maxsubpali,sep="\n")




  
