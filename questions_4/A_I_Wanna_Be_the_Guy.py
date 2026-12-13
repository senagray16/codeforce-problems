n = int(input())

a, *x = list(map(int,input().split()))
y = list(map(int,input().split()))

ss = set()
for i in x:
    ss.add(i)

for i in y:
    ss.add(i)

if len(ss) == n:
    print("I become the guy.")
else:
    print("Oh, my keyboard!")