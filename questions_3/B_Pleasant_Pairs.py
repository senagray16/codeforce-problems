t = int(input())
for _ in range(t):
    n = int(input())
    x= list(map(int,input().split()))
    num = 0
    for i in range(n):
        for j in range(i,n):
            if (i+1+j+1)==x[i]*x[j]:
                num +=1
    print(num)