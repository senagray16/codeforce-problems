t = int(input())

for _ in range(t):
    n, k , p = list(map(int,input().split()))
    x = list(map(int,input().split()))

    x.sort()

    y = [0]
    sum1 = 0
    for i in x:
        sum1 += i
        y.append(sum1)
    total = 0
    f = n//k
    for i in range(f):
        a = i*k + 1
        b = a + k - 1
        summ = y[b]-y[a-1]
        if summ > p:
            total += summ
        else:
            total += p
    if (f*k)<n:
        for i in range(f*k,n):
            total += x[i]
    print(total)
    
        
    


    
