import math

t = int(input())

for _ in range(t):
    n = int(input())
    gg = 0
    x = list(map(int,input().split()))
    arr = []
    for i in range(n-1):
        if i==0:
            a = x[i]
            b = int(math.log2(a))+1
            num = 0
            for ii in range(b):
                num+=2**ii
            arr.append(num)
        a = arr[-1]
        b = x[i]
        ma = max(a,b)
        p = int(math.log2(ma))+1
        num = 0
        for j in range(p):
            fir = (a>>j)&1
            las = (b>>j)&1
            if fir==0 and las==1:
                gg = 1
                break
            elif fir == 1 and las ==1:
                num+=2**j
            elif fir==0 and las==0:
                num+=2**j
        arr.append(num)
        if gg==1:
            break
    if gg==1:
        print(-1)
    else:
        print(arr)
            

        