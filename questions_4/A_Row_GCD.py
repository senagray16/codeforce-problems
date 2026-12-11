import math

def GCD(a,b):
    if b==0:
        return a
    return GCD(b,a%b)
n,k = map(int,input().split())
x = list(map(int,input().split()))
y = list(map(int,input().split()))

for i in y:
    arr = y.copy()
    for j in range(k):
        arr[j]+=i

    


    
