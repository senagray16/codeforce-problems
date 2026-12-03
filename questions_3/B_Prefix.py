t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int, input().split()))

    for i in range(n):
        if i == 0:
            a = x[0]   
            b = x[0]    
            ans = x[0]    
        else:
            
            best = max(x[i] - a, x[i], x[i] + a, x[i] - b, x[i] + b)
            if best > ans:
                ans = best

            
            a1 = max(x[i], a + x[i], 2 * a + x[i], b + x[i], 2 * b + x[i])
            b1 = min(x[i], a + x[i], 2 * a + x[i], b + x[i], 2 * b + x[i])

            a = a1
            b = b1

    print(ans)