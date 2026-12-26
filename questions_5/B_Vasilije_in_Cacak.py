t = int(input())

for _ in range(t):
    n,k,target = map(int,input().split())

    start = 1
    end = k

    su = (end*(end+1))//2
    if su>target:
        print("NO")
        continue
    if su==target:
        print("YES")
        continue

    a = target-su
    b = a//k

    start += b
    end+=b
    if end>n:
        print("NO")
        continue

    su = ((end*(end+1))//2)-(((start-1)*(start))//2)
    
    if target==su:
        print("YES")
        continue
    b = n-end
    if b>=1:
        print("YES")
    else:
        print("NO")
        
        
