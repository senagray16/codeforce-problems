t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    dik = {}
    for i in range(n):
        dik[a[i]] = i + 1
        
    ans = 0
    for i in range(n):
        v = a[i]
        idx1 = i + 1
        
        for m in range(v, 2 * n, v):
            idx2 = m - idx1
            k = m // v
            if idx2 > idx1 and idx2 <= n:
                if k in dik and dik[k] == idx2:
                    ans += 1
                    
    print(ans)