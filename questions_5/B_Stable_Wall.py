t = int(input())

for _ in range(t):
    row,column = map(int,input().split())
    arr = []
    for i in range(row):
        x = input()
        a = x.count("#")
        arr.append((a,x))
    arr.sort(reverse=True)
    safe = set()
    a = 1
    for i in arr:
        for j in range(column):
            if i[1][j]==".":
                safe.add(j)
            else:
                if j in safe:
                    a = 0
                    break
        if a==0:
            break
    if a==1:
        print("YES")
    else:
        print("NO")


