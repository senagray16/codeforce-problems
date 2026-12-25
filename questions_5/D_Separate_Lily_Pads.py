import math

t = int(input())
f = []
for i in range(32):
    f.append(2**i)

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))

    dik = {}
    for i in x:
        if i in dik.keys():
            dik[i]+=1
        else:
            dik[i] = 1

    ap =dik.keys()
    ap1 = ap[0]
    ap2 = 0

    while(ap2<=n):
        if dik[i]>1:
            a = dik[i]
            ans = 1
            for j in f:
                if dik[i]%j==0:
                    ans = j
            dik[i]-=1
            d = dik[i]+ans
            if d in dik.keys():
                dik[d]+=1
            else:
                dik[d]=1
        else:
            continue