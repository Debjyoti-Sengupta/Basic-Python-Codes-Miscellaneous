def remdup(l):
    dupindex=[]; dupfreelist=[];
    for i in range(len(l)-1):
        for j in range(i+1,len(l)):
            if l[i]==l[j]:
                dupindex.append(j)
    for i in range(len(l)):
        if i not in dupindex:
            dupfreelist.append(l[i])
    return (dupfreelist)


