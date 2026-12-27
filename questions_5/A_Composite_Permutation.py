t = int(input())

for _ in range(t):
    n = int(input())
    if n<=3:
        print(-1)
        continue
    arr = [4]
    for i in range(1,n+1):
        if i==1:
            continue
        if i==4:
            arr.append(1)
            continue
        arr.append(i)

    

    b = ""
    for i in arr:
        b += str(i)+" "
    print(b)
