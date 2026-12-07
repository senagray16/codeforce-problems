n, k = map(int,input().split())
x = list(map(int,input().split()))

x.sort()
result = x[:k]
if k==0:
    if x[0]==1:
        num = -1
    else:
        num = x[0]-1
elif len(x)>k:
    if x[k]==result[-1]:
        num = -1
    else:
        num = result[-1]
elif len(x)==k:
    num = result[-1]

print(num)