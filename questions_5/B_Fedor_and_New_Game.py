import math

n,m,k = map(int,input().split())
arr = []
for i in range(m+1):
    x = int(input())
    arr.append(x)
ma = max(arr)
x = arr.pop()

zero = []
one = []

a = int(math.log2(ma))+1
ans = 0
for i in range(a):
    b =(x>>i)&1
    if b==1:
        one.append(i)

for i in arr:
    count = 0
    for j in range(a):
        shi = (i>>j)&1
        if j in one:
            if shi!=1:
                count +=1
        else:
            if shi==1:
                count +=1

        if count>k:
            break

    if count<=k:
        ans+=1
print(ans)

