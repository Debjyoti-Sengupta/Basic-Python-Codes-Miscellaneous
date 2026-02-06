def multpoly(p1,p2):
    
    pres=[]; presind=[]; prep=[];
    pcombo=[]
    for i in range(len(p1)):
        for j in range(len(p2)):
            pres.append((p1[i][0]*p2[j][0],p1[i][1]+p2[j][1]))
    return(pres)

    for i in range(len(pres)):
        presind.append(pres[i][1])
    presind.sort()
    for i in range(len(presind)-1):
        if presind[i]==presind[i+1]:
            prep.append(presind[i])
    
    for i in range(len(prep)):
        a=0
        for j in range(len(pres)):
            if  prep[i]==pres[j][1]:
                a=a+pres[j][0]
        pcombo.append((a,prep[i]))
    
    for i in range(len(pres)):
        for j in range(len(prep)):
            if pres[i][1]==prep[j]:
                pres.remove(pres[i])
    pres.extend(pcombo)
    return(pres)
