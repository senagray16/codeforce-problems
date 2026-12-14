t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))

    dik = {}
    for i in x:
        if i in dik.keys():
            dik[i] +=1
        else:
            dik[i] = 1
    
    num = 0
    for i in dik.keys():
        if dik[i] ==1:
            num +=1
    if num==0:
        print(1)
    else:
        print(num)