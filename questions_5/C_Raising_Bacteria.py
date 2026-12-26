import math
t = int(input())

a = int(math.log2(t))+1
count=0
for i in range(a):
    b = (t>>i)&1
    if b==1:
        count+=1
print(count)
