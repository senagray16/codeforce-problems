import math
t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))

    a = 0
    for i in range(n-1,-1,-1):
        if i==n-1:
            continue
        else:
            if x[i]>=x[i+1]:
                if x[i+1]==0:
                    a = -1
                    break
                p = math.floor(math.log(x[i]/x[i+1],2)+1)
                a = a + p
                x[i] = x[i]// (2**p)
            else:
                continue
    print(a)
