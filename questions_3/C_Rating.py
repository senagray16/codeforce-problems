n, k = map(int,input().split())

arr1 = []

for i in range(k):
    a,b = input().split()
    arr1.append((b,a))
total = 0.0
arr1.sort()
arr2 = arr1[::-1]
for i in range(k):
    if arr1[i][1]=="S":
        total += int(arr1[i][0])
    else:
        b = int(arr1[i][0]) * (i+1)- total
        total +=  min(n, max(1, b))
t = 0.0
for i in range(k):
    if arr2[i][1]=="S":
        t += int(arr2[i][0])
    else:
        b = int(arr2[i][0]) * (i+1)- t
        t +=  min(n, max(1, b))
print(f"{t/k:.13f}", f"{total/k:.13f}")