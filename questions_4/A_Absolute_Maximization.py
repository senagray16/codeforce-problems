import math

t = int(input())
print()
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))

    ma = max(arr)
    if ma==0:
        print(0)
        continue
    
    if math.ceil(math.log2(ma))==math.log2(ma):
        ma = math.ceil(math.log2(ma))+1
    else:
        ma = math.ceil(math.log2(ma))
    a = 0

    for i in range(ma):
        for j in arr:
            b = j
            b = (j>>i)&1
            c = 0
            if b==1:
                c = 1
                a +=2**i
                break
    mi = 0  
      
    for i in range(ma):
        c = 0
        for j in arr:
            b = j
            b = (j>>i)&1
            if b==0:
                c = 1
                break
        if c==0:
            mi += 2**i
    print(a-mi)
            

    