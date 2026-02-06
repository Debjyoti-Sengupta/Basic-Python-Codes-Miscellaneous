def repeated(l):
  d={}; rep=[];
  for i in l:
    if i not in d.keys():
      counter=l.count(i)
      d[i]=counter
  for i in d.keys():
    if d[i]>1:
      rep.append(i)
  return(len(rep))
