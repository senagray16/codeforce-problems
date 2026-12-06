t = int(input())
total = 0
for _ in range(t):
    p, q = map(int,input().split())
    if q-p>=2:
        total +=1
print(total)

