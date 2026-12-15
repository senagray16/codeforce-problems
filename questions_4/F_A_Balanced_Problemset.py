import math

t = int(input())
for _ in range(t):
    x,n = map(int,input().split())

    a = 1   gggg
    ans = 1

    for i in range(1,math.isqrt(x)+1):
        if i*n>x:
            break
        else:
            if x%i==0:
                ans = i

    print(ans)
