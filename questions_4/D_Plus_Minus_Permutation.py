import math

t = int(input())

for _ in range(t):
    n,x,y = list(map(int,input().split()))

    a = max(x,y)
    b =min(x,y)

    h = math.lcm(a,b)
    
    num = n//h
    total = 0
    su = n 
    
    largs = n-(n//x-num)
    largl = n
    largl = (n*(n+1))//2
    largs = (largs*(largs+1))//2
    largn = largl-largs
    total += largn
    
    
    
    small = n//y-num
    smalln = (small*(small+1))//2
    total = total - smalln
    
    print(total)

