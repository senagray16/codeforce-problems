import math

n,x = map(int,input().split())

a = 0

b = int(math.sqrt(x))+1
for i in range(1,b):
    if x%i == 0:
        if x//i<=n and i<=n:
            a +=1
a = a*2

p = math.isqrt(x)
if p<=n:
    if p*p==x:
        a = a - 1
print(a)