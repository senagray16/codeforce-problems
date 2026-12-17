import math
t = int(input())
x = list(map(int,input().split()))

max1 = (10**6)+1
prime = [True]*max1
prime[0] = False
prime[1] = False

for i in range(2,max1):
    if prime[i]==True:
        a = i
        for j in range(2*a,max1,a):
            prime[j] = False

for i in range(t):
    y = x[i]
    if y==1:
        print("NO")
        continue 

    if math.floor(math.sqrt(y))!=math.sqrt(y):
        print("NO")
        continue

    y = int(math.sqrt(y))
    if prime[y]:
        print("YES")
    else:
        print("NO")
