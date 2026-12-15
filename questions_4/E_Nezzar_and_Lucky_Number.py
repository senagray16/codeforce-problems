t = int(input())

for _ in range(t):
    n, d = map(int,input().split())
    x = list(map(int,input().split()))

    for i in x:
        if i>=d*10:
            print("YES")
            continue
        elif str(d) in str(i):
            print("YES")
            continue
        else:
            a = i
            b = 0
            while(a>=0):
                a -= d
                if a>=0:
                    if str(d) in str(a):
                        print("YES")
                        b = 1
                        break
            if b==0:
                print("NO")
