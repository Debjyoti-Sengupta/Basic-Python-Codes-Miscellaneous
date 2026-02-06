p=input().strip()
s=[]
nextline=input().strip()
s.append(nextline)
while nextline.find("")<0:
  nextline=input().strip()
  s.append(nextline)
print(s)
for line in s:
  if line.find(p)!=-1:
    print(line)
