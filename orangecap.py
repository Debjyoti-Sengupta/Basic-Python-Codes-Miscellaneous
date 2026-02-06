def orangecap(d):
    total=0; pname=[];
    matches=list(d.keys())
    players=list(d.values())
    for i in range(0,len(players)):
        for x in (players[i].keys()):
            pname.append(x)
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
    pname=remdup(pname)

    ptotal={}
    for n in pname:
        ptotal[n]=0
        
    for x in matches:
        for n in pname:
            if n in d[x]:
                ptotal[n]=ptotal[n]+d[x][n]
    a=ptotal[pname[0]]
    cap=pname[0]
    for n in pname:
        if a<ptotal[n]:
            a=ptotal[n]
            cap=n
    return(cap,a)
