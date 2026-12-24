import math

t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))
    origin = 0
    last = -1
    a = 0
    ans = 0
    if n==1:
        print(1)
    for i in range(0,n):
        if i==0:
            if x[i]-x[i+1]==-1:
                ans +=1
            else:
                continue
        if abs(x[i]-x[i-1])>=2:
            a = 1
            break
        elif 
        
