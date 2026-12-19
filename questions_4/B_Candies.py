t = int(input())

for _ in range(t):
    n = int(input())

    if n%2==0:
        print(-1)
        continue

    a = []
    while(n>1):
        if ((n+1)/2)%2==1:
            a.append(1)
            n = (n+1)//2
        else:
            a.append(2)
            n = (n-1)//2
    print(len(a))
    b = ""
    for i in a[::-1]:
        b += str(i)+" "
    print(b)