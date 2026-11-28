t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))
    y = list(map(int,input().split()))

    a = 0

    sunny = 0
    aubry = 0

    for i in range(n):
        if x[i]>=y[i]:
            if a==0:
                sunny += x[i]
                aubry += y[i]
            else:
                aubry += x[i]
                sunny += y[i]
        else:
            if a==0:
                a = 1
            else:
                a = 0
    if sunny>aubry:
        print("Sunny")
    elif aubry>sunny:
        print("Aubrey")
    else:
        print("Draw")