import math

t = int(input())

for _ in range(t):
    x = int(input())
    y = str(x)

    y = map(int,list(y))
    arr = []
    for i in y:
        if i!=0:
            arr.append(i)
    
    a = math.lcm(*arr)
    f = x%a==0
    while(not f):
        x = x + 1
        y = str(x)

        y = map(int,list(y))
        arr = []
        for i in y:
            if i!=0:
                arr.append(i)
        
        a = math.lcm(*arr)
        f = x%a==0
    print(x)

    