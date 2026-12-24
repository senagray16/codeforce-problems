t = int(input())

for _ in range(t):
    a,d,l,r,k = map(int,input().split())
    minute = 0
    ring = 1
    while(ring<=k):
        if ring==1:
            minute += a
        else:
            minute += d

        if minute>=l and minute<=r:
            minute = r +1

        ring+=1
    print(minute)
        