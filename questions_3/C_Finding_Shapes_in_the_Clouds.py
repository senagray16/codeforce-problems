from collections import deque


t = int(input())

for _ in range(t):
    n = int(input())
    x = list(input())

    if (len(x)%2==1):
        print("NO")
        continue

    a = 0
    b = 1
    while(b<n):
        if x[a]==x[b]:
            for i in range(a+1,b):
                if x[i]=="1":
                    x[i]=="0"
                else:
                    x[i]=="1"
            a = 0
            b = 1
        else:
            b +=1
            a +=1
    if len(x)==0:
        print("YES")
    else:
        print("NO")
