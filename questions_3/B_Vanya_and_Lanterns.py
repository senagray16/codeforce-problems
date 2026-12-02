n,k = map(int,input().split())
x = list(map(float,input().split()))

x.sort()

a = float(0)
a = max(x[0],k-x[n-1])

for i in range(1,n):
    b = x[i]-x[i-1]
    b = b/2
    if b>=a:
        a = b
print(f"{a:.10f}")