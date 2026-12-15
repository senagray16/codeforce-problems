from collections import deque
t = int(input())

for _ in range(t):
    n,k = map(int,input().split())
    x = list(map(int,input().split()))

    i = 0
    j = 0
    sum = 0
    for i in x:
        sum +=i
    if sum==k:
        print(0)
        continue
    if sum<k:
        print(-1)
        continue

    sum = 0
    for i in range(n):
        if sum==k:
            j = i-1
            break
        else:
            sum += x[i]
    i = 0
    bench = j+1
    for i in range(j+1,n):
        try:
            a = j+x[j+1:].index(1)
        except(ValueError):
            break
        try:
            b = x[i:j].index(1)
        except:
            break

        bb = a-b+1
        if bb<bench:
            bench = bb
    print(bench)