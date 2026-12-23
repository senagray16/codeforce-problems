t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))
    ma = max(x)
    ind = x.index(ma)
    if x[-1]==ma:
        print(x[-1]-1)
    else:
        if ind == 0:
            print(ma-1)
        else:
            print(ma-2)