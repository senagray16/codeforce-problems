n = int(input())
 
x = list(map(int,input().split()))
 
a = -1
b = -1
for i in range(1,n):
    if x[i]<x[i-1] and a==-1:
        a = i-1
 
    if a!=-1 and b==-1:
        if x[i]>x[i-1]:
            b = i-1
 
    if a!=-1 and b!=-1:
        break
if a!=-1 and b==-1:
    b = n-1
if a!=-1:
    a = x.index(x[a])
middle = x[a:b+1]
result = x[:a]+middle[::-1]+x[b+1:]
 
x.sort()
if a == -1:
    print(0)
elif result == x:
    print(a+1,b+1)
else:
    print(-1)