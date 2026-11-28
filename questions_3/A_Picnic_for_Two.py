t = int(input())

for _ in range(t):
    l, a, b = list(map(int,input().split()))

    a1 = []
    b1 = []

    x = 0
    while(x%l not in a1):
        a1.append(x%l)
        x += a

    y = 0
    while(y%l not in b1):
        b1.append(y%l)
        y += b

    count = 0
    for i in a1:
        if i in b1:
            count +=1
    print(count)