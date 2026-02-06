N=int(input())
textin=input()
l=[]
for i in range(N):
  l.append(textin[i])
lrev=list(reversed(l))

LCWmat=[]
maxLCW=0
for i in range(N+1):
  LCWmat.append([])
for i in range(N+1):
  for j in range(N+1):
    LCWmat[i].append(0)
for c in range(N-1,-1,-1):
  for r in range(N-1,-1,-1):
    if l[r]==lrev[c]:
      LCWmat[r][c]=1+LCWmat[r+1][c+1]
    else:
      LCWmat[r][c]=0
    if LCWmat[r][c]>maxLCW:
      maxLCW=LCWmat[r][c]
      k=r; f=c;
if maxLCW==0:
  print("0")
else:
  lmaxsubpali=[]
  while LCWmat[k][f]>0:
    lmaxsubpali.append(l[k])
    k+=1; f+=1;
  maxsubpali=lmaxsubpali[0]
  for i in range(1,len(lmaxsubpali)):
    maxsubpali=maxsubpali+lmaxsubpali[i]
  print(maxLCW,maxsubpali,sep="\n")
