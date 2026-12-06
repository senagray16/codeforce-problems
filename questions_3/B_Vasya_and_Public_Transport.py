c1,c2,c3,c4 = list(map(int,input().split()))
n, m = map(int,input().split())

x= list(map(int,input().split()))
y = list(map(int,input().split()))

sum = 0
sum2 = 0
for i in x:
    if i*c1<=c2:
        sum += i*c1
    else:
        sum += c2
for i in y:
    if i*c1<=c2:
        sum2 += i*c1
    else:
        sum2 += c2
total = 0
if sum<=c3:
    total += sum
else:
    total += c3

total2 = 0
if sum2 <= c3:
    total2 += sum2
else:
    total2 += c3


result = min(total+total2,c4)
print(result)


