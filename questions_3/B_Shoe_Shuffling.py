t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))

    dik = {}
    a = 0
    for i in range(n):
        if x[i] in dik:
            dik[x[i]].append(i+1)
        else:
            dik[x[i]]=[i+1]
    for i in dik:
        if len(dik[i])==1:
            a = 1
            break
        dik[i] = [dik[i][-1]]+dik[i][:len(dik[i])-1]
    b = []
    if a==1:
        print(-1)
    else:
        for i in x:
            b.append(dik[i][0])
            dik[i].remove(dik[i][0])
        s = []
        for i in b:
            s.append(str(i))
        print(" ".join(s))
    

