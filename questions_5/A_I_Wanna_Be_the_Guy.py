n = int(input())

x = list(map(int,input().split()))
y = list(map(int,input().split()))

a =0
arr = set(x[1:]+y[1:])

for i in range(1,n+1):
    if i not in arr:
        a = 1
        break
if a==1:
    print("Oh, my keyboard!")
else:
    print("I become the guy.")kkk