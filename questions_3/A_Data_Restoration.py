n = int(input())
 
x = list(map(int,input().split()))
y = sorted(x)
 
i = 0
j = n-1
 
b = -1
a = -1
while(j>=i):
    if a==-1:
        if x[i]!=y[i]:
            a = i
        else:
            i +=1
    if b==-1:
        if x[j]!=y[j]:
            b = j
        else:
            j-=1
    if a!=-1 and b!=-1:
        break
 
 
if a==-1 and b==-1:
    print(0)
else:
    if a==0 and b==-1:
        f = x[::-1]
    elif a==0:
        f = x[b::-1]+x[b+1:]
    elif b==n-1:
        f = x[:a]+x[b:a-1:-1]
    else:
        f = x[:a]+x[b:a-1:-1]+x[b+1:]
    
    if f==y:
        print(a+1,b+1)
    else:
        print(-1)