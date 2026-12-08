t = int(input())

for _ in range(t):
    n = int(input())
    ans1 = -1
    ans2 = -1
    ans3 = -1


    dik1 = {}
    dik2 = {}
    dik3 = {}

    
    x = list(map(int,input().split()))
    y = list(map(int,input().split()))
    z = list(map(int,input().split()))

    

    a = sorted(x)
    b = sorted(y)
    c = sorted(z)
    for i in range(n):
        ans = max(a[i],b[i],c[i])
        if a[i]==ans and b[i]==ans and c[i]==ans:
            

    
        
    
