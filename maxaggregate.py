def maxaggregate(l):
  def list2dict(lpoly):
    dpoly={}
    for term in lpoly:
      name=term[0]
      score=term[1]
      if name in dpoly.keys():
        dpoly[name]=dpoly[name]+score
      else:
        dpoly[name]=score
    return(dpoly)
  toppers=[]; 
  dscores=list2dict(l)
  
  maxscore=-1
  for n in sorted(dscores.keys()):
    if dscores[n]>maxscore:
      maxscore=dscores[n]
      
  
  for n in sorted(dscores.keys()):
    if dscores[n]==maxscore:
      toppers.append(n)
  return(toppers)
