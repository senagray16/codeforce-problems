t = int(input())

for _ in range(t):
    x,y,z = map(int,input().split())

    if x>=y and x>=z:
        if y+z==x:
            print("YES")
            continue
    elif y>=z and y>=x:
        if z+x==y:
            print("YES")
            continue
    else:
        if x+y==z:
            print("YES")
            continue

    print("NO")