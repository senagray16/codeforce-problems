t= int(input())

for _ in range(t):
    n,k = map(int,input().split())
    x = list(map(int,input().split()))

    y = [0]
    sum = 0
    for i in x:
        sum +=i
        y.append(sum)

    i = 0
    j = k+1

    num = 0
    while(j<=n):
        sum = y[j]-y[i]
        if sum%k==0:
            num +=1

        if j-i==k+1:
            j +=1
            i = 0
            
        else:
            i +=1
    print(num)