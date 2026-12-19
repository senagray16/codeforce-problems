import math
n = int(input())

count = 1
arr = []
for i in range(n+1):
    arr.append(True)
arr[0] = 0
arr[1] = 0
for i in range(int(math.sqrt(n)) + 1):
    b = i
    a = b
    if type(arr[i])==bool and arr[i]==True:
        arr[b]= count
        while(n>=a):
            a += b
            if a<=n:
                arr[a] = count
        count+=1

for i in range(n+1):
    if type(arr[i])==bool:ddd
        arr[i] = count
        count +=1
f = ""
for i in arr[2:]:
    f += str(i)+" "


print(f)