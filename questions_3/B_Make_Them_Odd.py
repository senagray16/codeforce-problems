t = int(input())

for _ in range(t):
    n = int(input())

    x = list(map(int,input().split()))
    x.sort(reverse=True)
    i = 0
    k = 0
    while(i<n):
        if x[i]%2==0:
            k +=1
            a = x[i]
            b = x[i]/2
            for j in range(n):
                if x[i+j]==a:
                    x[i+j] /=2
        else:
            i +=1
    print(k)
    
            