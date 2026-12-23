t = int(input())

for _ in range(t):
    x = input()[::-1]
    bar = 1
    if x[0]=="L":
        print(-1)
        continue
    
    for i in x:
        if i=="S":
            a = bar + 1
            bar += a
        else:
            bar += 1
    print(bar)