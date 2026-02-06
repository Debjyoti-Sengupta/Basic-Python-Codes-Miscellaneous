def addpoly(p1,p2):
    
    pres=[]; p2cov=[];
    for i in range(len(p1)):
        b=0
        for j in range(len(p2)):
            if p1[i][1]==p2[j][1]:
                pres.append((p1[i][0]+p2[j][0],p1[i][1]))
                b=1
                p2cov.append(p2[j])
        if b==0:
            pres.append(p1[i])
    for i in p2:
        if i not in p2cov:
            pres.append(i)
    return(pres)
    
