def transpose(m):
    mt=[]
    ncol=len(m[0])
    nrow=len(m)
    for i in range(ncol):
        temp=[]
        for j in range(nrow):
            temp.append(m[j][i])
        mt.append(temp)
    return(mt)
