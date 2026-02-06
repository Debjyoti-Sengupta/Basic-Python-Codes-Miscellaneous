def sumsquare(l):
    odd=0; even=0;
    for i in l:
        if i%2==0:
            even=even+i*i
        else:
            odd=odd+i*i
    return([odd,even])

