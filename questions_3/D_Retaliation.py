t = int(input())

for _ in range(t):
    n = int(input())
    x= list(map(int,input().split()))

    a = range(1,n+1)
    b = range(n,0,-1)

    h = x.index(max(x))
    if a[h]>b[h]:
        c = "a"
    else:
        c = "b"
    i = max(a[h],b[h])
    j = min(a[h],b[h])
    f = (x[h]%i)
    g = x[h]//i

    for i in range(n):
        if c=="a":
            x[i] -= (g*a[i])
            x[i] -= (f*b[i])
        else:
            x[i] -= (g*b[i])
            x[i] -= (f*a[i])
    p = 0
    for i in x:
        if i!=0:
            p = 1
            break
    if p ==0:
        print("YES")
    else:
        print("NO")
