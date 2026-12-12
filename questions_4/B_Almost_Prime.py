import math
n = int(input())

arr = []
for i in range(n+1):
    arr.append(True)
arr[0] = False
arr[1] = False
for i in range(int(math.sqrt(n)) + 1):
    b = i
    a = b
    if arr[b]==True:
        while(n>=a):
            a += b
            if a<=n:
                arr[a] = False
count = 0
for i in range(3,n+1):
    a = []
    num = 0
    for j in range(len(arr[:i])):
        if arr[j]==True:
            if i%j==0:
                a.append(j)
                num +=1
    if num==2:
        count+=1

print(count)