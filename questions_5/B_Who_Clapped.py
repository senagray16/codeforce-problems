t = int(input())

for _ in range(t):
    n = int(input())

    x = list(map(int,input().split()))

    while(x):
        l = min(x)
        a = x.index(l)
        l +=1
        i = a-1
        j = a+1

        p1 = 0
        p2 = 0
        while(p1==0 or p2==0):
            if p1==0:
                if x[i]==l:
                    i-=1
                    if i==-1:
                       p1=1 
                else:
                    i-=1
                    p1=1

            if p2==0:
                if x[j]==l:
                    j+=1
                    if j==n:
                        p2=1 
                else:
                    j+=1
                    p2=1
        