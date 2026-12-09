n = int(input())
x = list(map(int,input().split()))
y = [""]*n
for i in range(n):
    y[x[i]-1]=str(i+1)

print(" ".join(y))