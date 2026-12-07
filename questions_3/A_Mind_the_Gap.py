n,s = map(int,input().split())
ltime = 0
result = -1
a = 0
for i in range(n):
    hour, minute = map(int,input().split())

    time = hour*60 + minute
    if i==0:
        if time>=s+1:
            result = 0
            a = 1
    if time - ltime-1>=2*s+1 and a==0:
        result = ltime + 1 + s
        a = 1
    ltime = time
if result == -1:
    result = time + s + 1
hour = result//60
minue = result%60
print(hour,minue)
    
